#!/usr/bin/env python3
"""Refresh the Bauhaus lists for the stand: Regalstollen and fittings.

bauhaus.info answers plain HTTP clients with a Cloudflare challenge, so every
request runs through ``moli fetch``, a real browser that solves the challenge.
Pages and API answers are cached by key and age: a rerun only loads what is
missing or older than ``--max-age-hours``, and ``--refresh`` leaves recently
refreshed entries alone. A page that does not carry the expected product is
never cached, and every request is retried a few times, because the site
throttles clients that ask too often.

Two lists come out of it:

* the Regalstollen: price, weight and stock per market, one row per wood and
  cross-section, the sizes the stander can be built from
* the fittings for the crossing: the exact variant that fits, pinned by product
  id, with its full URL, the price per stander and the same stock columns

Output is deterministic, so a refresh produces a diff of what actually changed:

* ``--csv``        one row per Regalstollen variant
* ``--availability`` one row per variant and market
* ``--doc``        the blocks between the generated markers on that page
* ``--hardware-csv`` one row per fitting, same for ``--hardware-availability``
* ``--hardware-doc`` the block between the hardware markers on its page

Usage:
    python3 tools/refresh_bauhaus.py             # use the cache
    python3 tools/refresh_bauhaus.py --refresh   # reload what is out of date
"""

from __future__ import annotations

import argparse
import csv
import datetime
import json
import math
import re
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

DEFAULT_URL = "https://www.bauhaus.info/leimholzrahmen/regalstollen/p/14083456"
DEFAULT_CSV = "docs/regalstollen-bauhaus.csv"
DEFAULT_AVAILABILITY_CSV = "docs/regalstollen-verfuegbarkeit.csv"
DEFAULT_DOC = "docs/regalstollen-bauhaus.md"
DEFAULT_HARDWARE_CSV = "docs/beschlaege-bauhaus.csv"
DEFAULT_HARDWARE_AVAILABILITY_CSV = "docs/beschlaege-verfuegbarkeit.csv"
DEFAULT_HARDWARE_DOC = "docs/beschlaege-bauhaus.md"
DEFAULT_CACHE = ".cache/bauhaus"
DEFAULT_MAX_AGE_HOURS = 1.0

# Home location used for the distances: the centroid of postcode 71149 Bondorf
# from OpenStreetMap. Change it if the workshop moves.
HOME = {"name": "Bondorf", "zip": "71149", "lat": 48.522251, "lon": 8.8259545}

PRICE_START, PRICE_END = "<!-- generated:start -->", "<!-- generated:end -->"
AVAILABILITY_START, AVAILABILITY_END = "<!-- availability:start -->", "<!-- availability:end -->"
HARDWARE_START, HARDWARE_END = "<!-- hardware:start -->", "<!-- hardware:end -->"

# The fittings of one crossing. Each entry is the variant that fits, not the
# product family: the shop gives every variant its own product id, so the id is
# what makes the URL point at M8 rather than at M6 or at a different length.
# ``amount`` is what one stander uses, in the unit the product is sold in.
HARDWARE = [
    {
        "purpose": "Bolzen",
        "short": "Bolzen",
        "id": "24579829",
        "amount": 0.24,
        "amount_unit": "m",
        "rejected": False,
    },
    {
        "purpose": "Gleitscheibe im Spalt",
        "short": "Gleitscheibe",
        "id": "10776932",
        "amount": 2,
        "amount_unit": "Stk.",
        "rejected": False,
    },
    {
        "purpose": "Unterlegscheibe außen",
        "short": "Scheibe außen",
        "id": "10826693",
        "amount": 4,
        "amount_unit": "Stk.",
        "rejected": False,
    },
    {
        "purpose": "Stoppmutter",
        "short": "Mutter",
        "id": "30585133",
        "amount": 4,
        "amount_unit": "Stk.",
        "rejected": False,
    },
    {
        "purpose": "Schlossschraube",
        "short": "Schlossschraube",
        "id": "23660289",
        "amount": 0,
        "amount_unit": "Stk.",
        "rejected": True,
    },
]

# A variant link: [2,5 m x 1,9 cm x 4,3 cm](/leimholzrahmen/regalstollen/p/14089371)
LINK_RE = re.compile(
    r"^\[(?P<label>[^\]]+)\]\((?P<path>/leimholzrahmen/regalstollen/p/(?P<id>\d+)[^)]*)\)$",
    re.MULTILINE,
)
SIZE_LABEL_RE = re.compile(r"^(?P<length>[\d,]+) m x (?P<width>[\d,]+) cm x (?P<thickness>[\d,]+) cm$")
WOOD_LINK_RE = re.compile(r"^\[(?:Buche|Eiche)\]\((?P<path>/[^)]*)\)$", re.MULTILINE)
WOOD_RE = re.compile(r"^### Holzart: (?P<wood>\S+)$", re.MULTILINE)
PRICE_RE = re.compile(r"\n(?P<price>\d+,\d{2})\n+pro Stück inkl\. MwSt\.\(1 m = (?P<per_m>[\d,]+,\d{2}) €\)")
# Any product price, with the unit it is sold in and the shop's own unit price.
GENERIC_PRICE_RE = re.compile(
    r"\n(?P<price>\d+,\d{2})\n+pro (?P<unit>[^\n(]+?) inkl\. MwSt\.(?:\((?P<detail>[^)]*)\))?"
)
DETAIL_PRICE_RE = re.compile(r"^1 (?P<unit>\S+) = (?P<value>[\d,]+) €$")
ONLINE_RE = re.compile(r"\nOnline bestellen\n\s*\n(?P<stock>[^\n]+)\n")
DELIVERY_RE = re.compile(r"\nLieferzeit ca\.: (?P<delivery>[^\n]+)\n")
DATASHEET_RE = re.compile(r"### Maße, Volumen- &(?:amp;)? Gewichtsangaben(.*?)(?=\n### |\Z)", re.DOTALL)
FIELD_RE = re.compile(r"\n(?P<key>[^\n]+)\n\s*\n(?P<value>[^\n]+)")
HEADER_RE = re.compile(r"^# (?P<title>[^\n]+)\n\n(?P<variant>[^\n]+)$", re.MULTILINE)
PACK_RE = re.compile(r"(?P<pack>\d+) Stk\.")

WOOD_ORDER = {"Buche": 0, "Eiche": 1}
CSV_COLUMNS = [
    "wood",
    "length_m",
    "width_mm",
    "thickness_mm",
    "price_eur",
    "price_eur_per_m",
    "price_eur_per_m2",
    "price_eur_per_m3",
    "weight_kg",
    "weight_kg_per_m",
    "density_kg_per_m3",
    "online_stock",
    "delivery",
    "url",
]
AVAILABILITY_COLUMNS = [
    "wood",
    "width_mm",
    "thickness_mm",
    "market",
    "market_zip",
    "distance_km",
    "quantity",
    "status",
]
HARDWARE_COLUMNS = [
    "purpose",
    "product",
    "variant",
    "article_no",
    "used",
    "pack",
    "price_eur",
    "weight_g",
    "amount_per_stand",
    "amount_unit",
    "cost_per_stand_eur",
    "online_stock",
    "delivery",
    "url",
]
HARDWARE_AVAILABILITY_COLUMNS = [
    "purpose",
    "article_no",
    "market",
    "market_zip",
    "distance_km",
    "quantity",
    "status",
]


@dataclass(frozen=True)
class Cache:
    """Downloaded pages and API answers, kept until they are outdated."""

    directory: Path
    refresh: bool
    max_age_hours: float

    def usable(self, path: Path) -> bool:
        if not path.exists():
            return False
        if not self.refresh:
            return True
        return time.time() - path.stat().st_mtime < self.max_age_hours * 3600


def moli() -> str:
    path = shutil.which("moli") or str(Path.home() / ".local" / "bin" / "moli")
    if not Path(path).exists():
        sys.exit(
            "moli not found. Install it from https://github.com/lexmount/moli/releases "
            "and put it on PATH."
        )
    return path


def fetch(url: str, cache: Cache) -> str:
    """Page text for one product, from the cache while it is fresh."""
    product_id = re.search(r"/p/(\d+)", url)
    if not product_id:
        sys.exit(f"no product id in {url}")
    path = cache.directory / f"{product_id.group(1)}.md"
    if cache.usable(path):
        text = path.read_text(encoding="utf-8")
        if text.strip():
            return text
    print(f"fetch {url}", file=sys.stderr)
    result = subprocess.run(
        [moli(), "fetch", "--dump", "markdown", "--wait-until", "domstable", url],
        capture_output=True,
        text=True,
    )
    text = result.stdout
    # Only keep pages that carry the product: a Cloudflare challenge is short and
    # would otherwise poison the cache.
    if f"Prod.-Nr. {product_id.group(1)}" in text:
        cache.directory.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return text


def api(name: str, path: str, cache: Cache) -> dict:
    """JSON answer of one of the shop's own endpoints, called from a product page."""
    cached = cache.directory / "api" / f"{name}.json"
    if cache.usable(cached):
        return json.loads(cached.read_text(encoding="utf-8"))
    print(f"api {path}", file=sys.stderr)
    script = (
        "(async () => { const response = await fetch(" + json.dumps(path) + "); "
        'if (!response.ok) throw new Error("HTTP " + response.status); '
        "return await response.json(); })()"
    )
    result = subprocess.run(
        [moli(), "fetch", "--eval", script, DEFAULT_URL],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0 or not result.stdout.strip():
        sys.exit(f"api call failed for {path}: {result.stderr.strip()}")
    payload = json.loads(result.stdout)
    cached.parent.mkdir(parents=True, exist_ok=True)
    cached.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    return payload


def with_retries(
    action: Callable[[], object],
    what: str,
    delay: float,
    attempts: int,
    valid: Callable[[object], bool] = bool,
) -> object:
    for number in range(1, attempts + 1):
        try:
            value = action()
        except (ValueError, KeyError, SystemExit) as error:
            value = None
            print(f"warning: {what}: {error} (attempt {number}/{attempts})", file=sys.stderr)
        if valid(value):
            return value
        time.sleep(delay * number)
    sys.exit(f"giving up on {what}. Try again later, the cache keeps what worked.")


def number(text: str) -> float:
    """German number text such as '1.234,56' or '1,9' as a float."""
    return float(text.replace(".", "").replace(",", "."))


def absolute(path: str) -> str:
    return "https://www.bauhaus.info" + path.split("?")[0]


def variant_links(markdown: str) -> list[str]:
    """Absolute variant URLs of one wood page, without the fallback query."""
    return [
        absolute(match.group("path"))
        for match in LINK_RE.finditer(markdown)
        if SIZE_LABEL_RE.match(match.group("label"))
    ]


def has_product(markdown: str) -> bool:
    return bool(WOOD_RE.search(markdown) and PRICE_RE.search(markdown) and DATASHEET_RE.search(markdown))


def stock_line(markdown: str) -> str:
    """What the page says about online stock, empty when it names no quantity."""
    match = ONLINE_RE.search(markdown)
    if not match:
        return ""
    text = match.group("stock").strip()
    # A page that is not sold online puts the seller line in the same place.
    return "" if text.startswith("Verkäufer") else text


def parse_variant(markdown: str, url: str) -> dict:
    wood = WOOD_RE.search(markdown)
    price = PRICE_RE.search(markdown)
    datasheet = DATASHEET_RE.search(markdown)
    if not (wood and price and datasheet):
        raise ValueError(f"no product data for {url}")

    fields = {
        match.group("key").strip(): match.group("value").strip()
        for match in FIELD_RE.finditer(datasheet.group(1))
    }
    delivery = DELIVERY_RE.search(markdown)
    length_m = number(fields["Länge"].removesuffix("m").strip())
    width_mm = number(fields["Breite"].removesuffix("cm").strip()) * 10
    thickness_mm = number(fields["Stärke"].removesuffix("cm").strip()) * 10
    weight_kg = number(fields["Gewicht (Netto)"].removesuffix("kg").strip())

    price_eur = number(price.group("price"))
    volume_m3 = length_m * width_mm / 1000 * thickness_mm / 1000
    area_m2 = length_m * max(width_mm, thickness_mm) / 1000

    # The page states a price per metre of its own: use it as a consistency check.
    stated_per_m = number(price.group("per_m"))
    computed_per_m = price_eur / length_m
    if abs(stated_per_m - computed_per_m) > 0.02:
        print(
            f"warning: {url} states {stated_per_m} EUR/m, price/length is {computed_per_m:.2f}",
            file=sys.stderr,
        )

    return {
        "id": re.search(r"/p/(\d+)", url).group(1),
        "wood": wood.group("wood"),
        "length_m": length_m,
        "width_mm": width_mm,
        "thickness_mm": thickness_mm,
        "price_eur": price_eur,
        "price_eur_per_m": round(computed_per_m, 2),
        "price_eur_per_m2": round(price_eur / area_m2, 2),
        "price_eur_per_m3": round(price_eur / volume_m3),
        "weight_kg": weight_kg,
        "weight_kg_per_m": round(weight_kg / length_m, 2),
        "density_kg_per_m3": round(weight_kg / volume_m3),
        "online_stock": stock_line(markdown),
        "delivery": delivery.group("delivery").strip() if delivery else "",
        "url": url,
    }


def grams(text: str) -> float:
    """Weight in grams from a page field such as '300 g' or '0,3 kg'."""
    if text.strip().endswith("kg"):
        return number(text.strip().removesuffix("kg").strip()) * 1000
    return number(text.strip().removesuffix("g").strip())


def length_m(text: str) -> float:
    """Length in metres from a page field such as '1 m' or '100 mm'."""
    value = text.strip()
    if value.endswith("mm"):
        return number(value.removesuffix("mm").strip()) / 1000
    if value.endswith("m"):
        return number(value.removesuffix("m").strip())
    return 0.0


def canonical(markdown: str, product_id: str) -> str:
    """The shop's own address of this variant, or the short form that redirects there."""
    link = re.search(r"\((?P<path>/[^()\s]*/p/" + re.escape(product_id) + r")\)", markdown)
    return absolute(link.group("path")) if link else f"https://www.bauhaus.info/p/{product_id}"


def parse_hardware(markdown: str, entry: dict) -> dict:
    """One pinned variant: text, price per purchase unit and cost per stander."""
    product_id = entry["id"]
    start = markdown.find(f"Prod.-Nr. {product_id}")
    page = markdown[start:] if start >= 0 else markdown
    header = HEADER_RE.search(page)
    price = GENERIC_PRICE_RE.search(page)
    datasheet = DATASHEET_RE.search(page)
    if not (header and price and datasheet):
        raise ValueError(f"no product data for {product_id}")

    fields = {
        match.group("key").strip(): match.group("value").strip()
        for match in FIELD_RE.finditer(datasheet.group(1))
    }
    delivery = DELIVERY_RE.search(page)
    pack = PACK_RE.search(header.group("variant"))
    pieces = int(pack.group("pack")) if pack else 1
    price_eur = number(price.group("price"))
    weight_g = grams(fields["Gewicht (Netto)"])
    length_label = fields.get("Länge", "")

    if entry["amount_unit"] == "m":
        metres = length_m(length_label)
        if not metres:
            raise ValueError(f"no length on the page of {product_id}")
        price_per_unit = price_eur / pieces / metres
        # The page states a price per metre of its own: check the arithmetic.
        stated = DETAIL_PRICE_RE.match((price.group("detail") or "").strip())
        if stated and stated.group("unit") == "m":
            if abs(number(stated.group("value")) - price_per_unit) > 0.02:
                print(
                    f"warning: {product_id} states {stated.group('value')} EUR/m, "
                    f"price/length is {price_per_unit:.2f}",
                    file=sys.stderr,
                )
    else:
        price_per_unit = price_eur / pieces

    return {
        "purpose": entry["purpose"],
        "short": entry["short"],
        "rejected": entry["rejected"],
        "id": product_id,
        "article_no": product_id,
        "used": not entry["rejected"],
        "product": header.group("title").strip(),
        "variant": re.sub(r"Millimeter \(mm\)", "mm", header.group("variant").strip()),
        "pack": f"{pieces} Stk." if pieces > 1 else (length_label or "1 Stück"),
        "price_eur": price_eur,
        "weight_g": round(weight_g),
        "amount_per_stand": entry["amount"],
        "amount_unit": entry["amount_unit"],
        "cost_per_stand_eur": round(entry["amount"] * price_per_unit, 2),
        "online_stock": stock_line(page),
        "delivery": delivery.group("delivery").strip() if delivery else "",
        "url": canonical(page, product_id),
    }


def distance_km(a: dict, b: dict) -> float:
    """Great-circle distance between two points given as lat/lon."""
    radius = 6371.0
    delta_lat = math.radians(b["lat"] - a["lat"])
    delta_lon = math.radians(b["lon"] - a["lon"])
    h = (
        math.sin(delta_lat / 2) ** 2
        + math.cos(math.radians(a["lat"]))
        * math.cos(math.radians(b["lat"]))
        * math.sin(delta_lon / 2) ** 2
    )
    return 2 * radius * math.asin(math.sqrt(h))


def reference_stores(cache: Cache) -> list[dict]:
    """Markets the shop returns near home, nearest first.

    Each one anchors its own availability query, because a market answers with
    the markets of its region and a new market can point at the wrong region.
    Asking every anchor and merging the answers keeps the other markets visible.
    """
    query = (
        f"/api/stores-search?lat={HOME['lat']}&lng={HOME['lon']}"
        f"&user_lat={HOME['lat']}&user_lng={HOME['lon']}"
    )
    payload = api(
        f"stores-search-{HOME['lat']}-{HOME['lon']}",
        query,
        cache,
    )
    stores = payload.get("stores") or []
    if not stores:
        sys.exit(f"no market found near {HOME['name']}")
    references = [
        {
            "id": int(store["store_id"]),
            "name": store["display_name"],
            "zip": store["address"]["zipcode"],
            "lat": store["location"]["lat"],
            "lon": store["location"]["lng"],
        }
        for store in stores
    ]
    return sorted(references, key=lambda reference: distance_km(HOME, reference))


def store_details(store_id: int, cache: Cache) -> dict:
    payload = api(f"store-data-{store_id}", f"/api/store-data-compact?storeId={store_id}", cache)
    geo = payload["address"]["geolocation"]
    return {
        "id": store_id,
        "name": payload["display_name"],
        "zip": payload["address"]["zip"],
        "lat": geo["latitude"],
        "lon": geo["longitude"],
    }


def markets_near(references: list[dict], cache: Cache, radius_km: float, delay: float, attempts: int) -> list[dict]:
    """Markets within ``radius_km`` of home, nearest first.

    The shop has no store list endpoint with a free radius, but the availability
    detail of any product lists every market in its radius, including those
    without stock. Ask it around every reference market and merge the results.
    Two records with the same name and postcode are one market after a move, so
    keep the nearer entry.
    """
    location_ids: set[int] = set()
    for reference in references:
        details = with_retries(
            lambda reference=reference: api(
                f"availability-detail-{DEFAULT_URL.rsplit('/', 1)[-1]}-{reference['id']}-100",
                f"/api/product-availability/availability-detail/{DEFAULT_URL.rsplit('/', 1)[-1]}"
                f"?storeId={reference['id']}&searchRadius=100",
                cache,
            )["data"]["data"],
            f"market list of {reference['id']}",
            delay,
            attempts,
        )
        # Only look up markets that can be within reach: the radius of the list
        # is measured from the reference market, not from home.
        home_to_reference = distance_km(HOME, reference)
        for row in details or []:
            if float(row["distance"]) - home_to_reference > radius_km:
                continue
            location_ids.add(int(row["location_id"]))

    markets = []
    for store_id in sorted(location_ids):
        market = store_details(store_id, cache)
        market["distance_km"] = round(distance_km(HOME, market), 1)
        if market["distance_km"] <= radius_km:
            markets.append(market)
    markets.sort(key=lambda market: (market["distance_km"], market["id"]))
    unique = []
    seen = set()
    for market in markets:
        key = (market["name"], market["zip"])
        if key in seen:
            continue
        seen.add(key)
        unique.append(market)
    print(len(unique), "markets within", radius_km, "km", file=sys.stderr)
    return unique


def availability(product_id: str, references: list[dict], cache: Cache) -> dict:
    merged = {}
    for reference in references:
        payload = api(
            f"availability-detail-{product_id}-{reference['id']}-100",
            f"/api/product-availability/availability-detail/{product_id}"
            f"?storeId={reference['id']}&searchRadius=100",
            cache,
        )
        rows = payload.get("data", {}).get("data")
        if rows is None:
            # Items the shop does not keep on shelves, such as the A4 stop nut, get an
            # empty answer instead of a list of markets.
            continue
        for row in rows:
            merged[int(row["location_id"])] = row
    return merged


def collect_variants(cache: Cache, delay: float, attempts: int) -> list[dict]:
    """Every wood has its own page, and each page lists the sizes its stock covers."""

    def wood_links() -> list[str]:
        text = fetch(DEFAULT_URL, cache)
        return [absolute(match.group("path")) for match in WOOD_LINK_RE.finditer(text)]

    pages = [DEFAULT_URL] + [url for url in wood_links() if url != DEFAULT_URL]
    variant_urls: list[str] = []
    for page in pages:
        def links(page=page) -> list[str]:
            return variant_links(fetch(page, cache))

        for url in with_retries(links, f"variants of {page}", delay, attempts):
            if url not in variant_urls:
                variant_urls.append(url)

    variants = []
    for url in variant_urls:
        def load(url=url) -> str:
            text = fetch(url, cache)
            return text if has_product(text) else None

        text = with_retries(load, f"product {url}", delay, attempts)
        variants.append(parse_variant(text, url))

    return sorted(
        variants,
        key=lambda variant: (
            WOOD_ORDER.get(variant["wood"], 9),
            variant["width_mm"],
            variant["thickness_mm"],
        ),
    )


def collect_hardware(cache: Cache, delay: float, attempts: int) -> list[dict]:
    """The pinned variants, one page each; the id is what keeps the URL exact."""
    items = []
    for entry in HARDWARE:
        def load(entry=entry) -> dict:
            product_id = entry["id"]
            text = fetch(f"https://www.bauhaus.info/p/{product_id}", cache)
            if f"Prod.-Nr. {product_id}" not in text:
                return None
            return parse_hardware(text, entry)

        items.append(with_retries(load, f"product {entry['id']}", delay, attempts))
    return items


def write_csv(rows: list[dict], columns: list[str], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def german(value: float, digits: int = 2) -> str:
    return f"{value:.{digits}f}".replace(".", ",")


def trim(value: float) -> str:
    """2.0 as '2', 0.24 as '0,24'."""
    return german(value).rstrip("0").rstrip(",")


def weight_label(value: float) -> str:
    return f"{value:.0f} g" if value < 1000 else f"{trim(value / 1000)} kg"


def price_block(variants: list[dict], retrieved: datetime.date) -> str:
    lines = [
        PRICE_START,
        f"Stand: {retrieved.isoformat()}",
        "",
        "| Holz | Querschnitt (B × S) | Preis je 2,5 m | €/m | €/m² | €/m³ | Gewicht | kg/m | kg/m³ |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for variant in variants:
        lines.append(
            "| {wood} | {width:.0f} × {thickness:.0f} mm | {price} € | {per_m} | {per_m2} | {per_m3:.0f} "
            "| {weight} kg | {kg_per_m} | {density:.0f} |".format(
                wood=variant["wood"],
                width=variant["width_mm"],
                thickness=variant["thickness_mm"],
                price=german(variant["price_eur"]),
                per_m=german(variant["price_eur_per_m"]),
                per_m2=german(variant["price_eur_per_m2"]),
                per_m3=variant["price_eur_per_m3"],
                weight=german(variant["weight_kg"], 1),
                kg_per_m=german(variant["weight_kg_per_m"]),
                density=variant["density_kg_per_m3"],
            )
        )
    lines.append(PRICE_END)
    return "\n".join(lines)


def label(variant: dict) -> str:
    return f"{variant['width_mm']:.0f} × {variant['thickness_mm']:.0f}"


def availability_block(
    variants: list[dict], markets: list[dict], stock: dict, retrieved: datetime.date, radius_km: float
) -> str:
    lines = [
        AVAILABILITY_START,
        f"Stand: {retrieved.isoformat()}. Entfernungen ab {HOME['zip']} {HOME['name']}, "
        f"höchstens {radius_km:.0f} km.",
        "",
        "Die Zahlen sind der Bestand, den der Markt beim Abruf hatte; „–“ heißt nichts vorrätig.",
        "",
        "**Onlinehandel**",
        "",
        "| Holz | Querschnitt | Bestand online | Lieferzeit |",
        "|---|---|---|---|",
    ]
    for variant in variants:
        lines.append(
            f"| {variant['wood']} | {label(variant)} mm | {variant['online_stock'] or '–'} "
            f"| {variant['delivery'] or '–'} |"
        )
    lines += ["", "**Märkte im Umkreis**", "", "| Markt | PLZ | Entfernung |", "|---|---|---|"]
    for market in markets:
        lines.append(f"| {market['name']} | {market['zip']} | {german(market['distance_km'], 1)} km |")

    for wood in ("Buche", "Eiche"):
        column_variants = [variant for variant in variants if variant["wood"] == wood]
        if not column_variants:
            continue
        lines.append("")
        lines.append(f"**{wood}** (Stück je Markt, Querschnitt in mm)")
        lines.append("")
        header = "| Markt | " + " | ".join(label(variant) for variant in column_variants) + " |"
        lines.append(header)
        lines.append("|---" * (len(column_variants) + 1) + "|")
        for market in markets:
            cells = []
            for variant in column_variants:
                row = stock.get(variant["id"], {}).get(market["id"])
                quantity = int(row["available_quantity"]) if row else 0
                cells.append(str(quantity) if quantity else "–")
            lines.append(f"| {market['name']} | " + " | ".join(cells) + " |")

    lines.append(AVAILABILITY_END)
    return "\n".join(lines)


def hardware_block(
    items: list[dict], markets: list[dict], stock: dict, retrieved: datetime.date, radius_km: float
) -> str:
    lines = [
        HARDWARE_START,
        f"Stand: {retrieved.isoformat()}. Entfernungen ab {HOME['zip']} {HOME['name']}, "
        f"höchstens {radius_km:.0f} km.",
        "",
        "| Verwendung | Produkt und Variante | Art.-Nr. | Packung | Gewicht | Preis | je Ständer | Kosten je Ständer |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for item in items:
        purpose = item["purpose"] + (" (geprüft, nicht verwendet)" if item["rejected"] else "")
        cells = [
            purpose,
            f"[{item['product']} – {item['variant']}]({item['url']})",
            item["id"],
            item["pack"],
            weight_label(item["weight_g"]),
            f"{german(item['price_eur'])} €",
            "–" if item["rejected"] else f"{trim(item['amount_per_stand'])} {item['amount_unit']}",
            "–" if item["rejected"] else f"{german(item['cost_per_stand_eur'])} €",
        ]
        lines.append("| " + " | ".join(cells) + " |")

    total = sum(item["cost_per_stand_eur"] for item in items if not item["rejected"])
    lines += ["", f"Zusammen **{german(total)} €** je Ständer."]

    lines += ["", "**Onlinehandel**", "", "| Verwendung | Bestand online | Lieferzeit |", "|---|---|---|"]
    for item in items:
        purpose = item["purpose"] + (" (geprüft, nicht verwendet)" if item["rejected"] else "")
        lines.append(f"| {purpose} | {item['online_stock'] or '–'} | {item['delivery'] or '–'} |")

    lines += [
        "",
        "**Märkte im Umkreis** (Stück je Markt)",
        "",
        "| Markt | PLZ | Entfernung | " + " | ".join(item["short"] for item in items) + " |",
        "|---|---|---" + "|---" * len(items) + "|",
    ]
    for market in markets:
        cells = []
        for item in items:
            row = stock.get(item["id"], {}).get(market["id"])
            quantity = int(row["available_quantity"]) if row else 0
            cells.append(str(quantity) if quantity else "–")
        lines.append(
            f"| {market['name']} | {market['zip']} | {german(market['distance_km'], 1)} km | "
            + " | ".join(cells)
            + " |"
        )

    offline = [item["purpose"] for item in items if not stock.get(item["id"])]
    if offline:
        lines += [
            "",
            "Ohne Zahlen: " + ", ".join(offline) + " – dafür gibt der Markt keinen Bestand an, "
            "der Artikel läuft nur über den Onlinehandel oder das Fachcentrum.",
        ]

    lines += ["", "**Direktlinks** – jeweils die Variante, die zum Ständer passt", ""]
    for item in items:
        lines.append(f"- {item['purpose']}: <{item['url']}>")

    lines.append(HARDWARE_END)
    return "\n".join(lines)


def replace_block(path: Path, start: str, end: str, block: str) -> None:
    text = path.read_text(encoding="utf-8")
    if start not in text or end not in text:
        sys.exit(f"{path} has no {start} / {end} block")
    head, rest = text.split(start, 1)
    tail = rest.split(end, 1)[1]
    path.write_text(head + block + tail, encoding="utf-8")


def hardware_rows(items: list[dict], markets: list[dict], stock: dict) -> list[dict]:
    rows = []
    for item in items:
        by_market = stock.get(item["id"], {})
        for market in markets:
            row = by_market.get(market["id"])
            rows.append(
                {
                    "purpose": item["purpose"],
                    "article_no": item["id"],
                    "market": market["name"],
                    "market_zip": market["zip"],
                    "distance_km": market["distance_km"],
                    "quantity": int(row["available_quantity"]) if row else 0,
                    "status": row["status"] if row else "UNKNOWN",
                }
            )
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--cache", default=DEFAULT_CACHE, help="directory for downloaded answers")
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="reload entries older than --max-age-hours instead of using them as they are",
    )
    parser.add_argument(
        "--max-age-hours",
        type=float,
        default=DEFAULT_MAX_AGE_HOURS,
        help="with --refresh, keep cached entries younger than this many hours (default: %(default)s; 0 reloads all)",
    )
    parser.add_argument("--csv", default=DEFAULT_CSV, help="price CSV file to write")
    parser.add_argument("--availability", default=DEFAULT_AVAILABILITY_CSV, help="availability CSV file")
    parser.add_argument("--doc", default=DEFAULT_DOC, help="Markdown page whose blocks are replaced")
    parser.add_argument("--hardware-csv", default=DEFAULT_HARDWARE_CSV, help="fitting CSV file")
    parser.add_argument(
        "--hardware-availability", default=DEFAULT_HARDWARE_AVAILABILITY_CSV, help="fitting availability CSV"
    )
    parser.add_argument("--hardware-doc", default=DEFAULT_HARDWARE_DOC, help="fitting Markdown page")
    parser.add_argument("--radius-km", type=float, default=50.0, help="market radius around home")
    parser.add_argument("--delay", type=float, default=5.0, help="seconds to wait before a retry")
    parser.add_argument("--attempts", type=int, default=3, help="tries per request")
    args = parser.parse_args()

    cache = Cache(Path(args.cache), args.refresh, args.max_age_hours)
    retrieved = datetime.date.today()

    variants = collect_variants(cache, args.delay, args.attempts)
    references = reference_stores(cache)
    markets = markets_near(references, cache, args.radius_km, args.delay, args.attempts)

    stock = {}
    rows = []
    for variant in variants:
        by_market = with_retries(
            lambda variant=variant: availability(variant["id"], references, cache),
            f"availability of {variant['id']}",
            args.delay,
            args.attempts,
            valid=lambda value: value is not None,
        )
        stock[variant["id"]] = by_market
        for market in markets:
            row = by_market.get(market["id"])
            rows.append(
                {
                    "wood": variant["wood"],
                    "width_mm": variant["width_mm"],
                    "thickness_mm": variant["thickness_mm"],
                    "market": market["name"],
                    "market_zip": market["zip"],
                    "distance_km": market["distance_km"],
                    "quantity": int(row["available_quantity"]) if row else 0,
                    "status": row["status"] if row else "UNKNOWN",
                }
            )

    write_csv(variants, CSV_COLUMNS, Path(args.csv))
    write_csv(rows, AVAILABILITY_COLUMNS, Path(args.availability))
    replace_block(Path(args.doc), PRICE_START, PRICE_END, price_block(variants, retrieved))
    replace_block(
        Path(args.doc),
        AVAILABILITY_START,
        AVAILABILITY_END,
        availability_block(variants, markets, stock, retrieved, args.radius_km),
    )

    items = collect_hardware(cache, args.delay, args.attempts)
    hardware_stock = {}
    for item in items:
        hardware_stock[item["id"]] = with_retries(
            lambda item=item: availability(item["id"], references, cache),
            f"availability of {item['id']}",
            args.delay,
            args.attempts,
            valid=lambda value: value is not None,
        )

    write_csv(items, HARDWARE_COLUMNS, Path(args.hardware_csv))
    write_csv(
        hardware_rows(items, markets, hardware_stock),
        HARDWARE_AVAILABILITY_COLUMNS,
        Path(args.hardware_availability),
    )
    replace_block(
        Path(args.hardware_doc),
        HARDWARE_START,
        HARDWARE_END,
        hardware_block(items, markets, hardware_stock, retrieved, args.radius_km),
    )

    print(
        f"{len(variants)} variants, {len(items)} fittings, {len(markets)} markets; wrote "
        f"{args.csv}, {args.availability}, {args.hardware_csv}, {args.hardware_availability} "
        f"and updated {args.doc} and {args.hardware_doc}",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
