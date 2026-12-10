#!/usr/bin/env python3
"""Refresh the Bauhaus Regalstollen price, weight and availability list.

bauhaus.info answers plain HTTP clients with a Cloudflare challenge, so every
request runs through ``moli fetch``, a real browser that solves the challenge.
Pages and API answers are cached by key: a rerun only loads what changed, and
``--refresh`` forces a full reload. A page that does not carry a product is
never cached, and every request is retried a few times, because the site
throttles clients that ask too often.

The availability part shows the markets in a radius around a home postcode and
what each of them had in stock when the data was fetched.

Output is deterministic, so a refresh produces a diff of what actually changed:

* ``--csv``        one row per variant, sorted by wood and cross-section
* ``--availability`` one row per variant and market
* ``--doc``        the blocks between the generated markers in the Markdown page

Usage:
    python3 tools/refresh_regalstollen.py             # use the cache
    python3 tools/refresh_regalstollen.py --refresh   # reload every page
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
from pathlib import Path
from typing import Callable

DEFAULT_URL = "https://www.bauhaus.info/leimholzrahmen/regalstollen/p/14083456"
DEFAULT_CSV = "docs/regalstollen-bauhaus.csv"
DEFAULT_AVAILABILITY_CSV = "docs/regalstollen-verfuegbarkeit.csv"
DEFAULT_DOC = "docs/regalstollen-bauhaus.md"
DEFAULT_CACHE = ".cache/bauhaus"

# Home location used for the distances: the centroid of postcode 71149 Bondorf
# from OpenStreetMap. Change it if the workshop moves.
HOME = {"name": "Bondorf", "zip": "71149", "lat": 48.522251, "lon": 8.8259545}

PRICE_START, PRICE_END = "<!-- generated:start -->", "<!-- generated:end -->"
AVAILABILITY_START, AVAILABILITY_END = "<!-- availability:start -->", "<!-- availability:end -->"

# A variant link: [2,5 m x 1,9 cm x 4,3 cm](/leimholzrahmen/regalstollen/p/14089371)
LINK_RE = re.compile(
    r"^\[(?P<label>[^\]]+)\]\((?P<path>/leimholzrahmen/regalstollen/p/(?P<id>\d+)[^)]*)\)$",
    re.MULTILINE,
)
SIZE_LABEL_RE = re.compile(r"^(?P<length>[\d,]+) m x (?P<width>[\d,]+) cm x (?P<thickness>[\d,]+) cm$")
WOOD_LINK_RE = re.compile(r"^\[(?:Buche|Eiche)\]\((?P<path>/[^)]*)\)$", re.MULTILINE)
WOOD_RE = re.compile(r"^### Holzart: (?P<wood>\S+)$", re.MULTILINE)
PRICE_RE = re.compile(r"\n(?P<price>\d+,\d{2})\n+pro Stück inkl\. MwSt\.\(1 m = (?P<per_m>[\d,]+,\d{2}) €\)")
ONLINE_RE = re.compile(r"\nOnline bestellen\n\s*\n(?P<stock>[^\n]+)\n")
DELIVERY_RE = re.compile(r"\nLieferzeit ca\.: (?P<delivery>[^\n]+)\n")
DATASHEET_RE = re.compile(r"### Maße, Volumen- &(?:amp;)? Gewichtsangaben(.*?)(?=\n### |\Z)", re.DOTALL)
FIELD_RE = re.compile(r"\n(?P<key>[^\n]+)\n\s*\n(?P<value>[^\n]+)")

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


def moli() -> str:
    path = shutil.which("moli") or str(Path.home() / ".local" / "bin" / "moli")
    if not Path(path).exists():
        sys.exit(
            "moli not found. Install it from https://github.com/lexmount/moli/releases "
            "and put it on PATH."
        )
    return path


def fetch(url: str, cache: Path, refresh: bool) -> str:
    """Page text for one product, from the cache unless it is missing or stale."""
    product_id = re.search(r"/p/(\d+)", url)
    if not product_id:
        sys.exit(f"no product id in {url}")
    path = cache / f"{product_id.group(1)}.md"
    if path.exists() and not refresh:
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
    # Only keep pages that carry a product: a Cloudflare challenge is short and
    # would otherwise poison the cache.
    if text.strip() and "# Regalstollen" in text:
        cache.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return text


def api(name: str, path: str, cache: Path, refresh: bool) -> dict:
    """JSON answer of one of the shop's own endpoints, called from a product page."""
    cached = cache / "api" / f"{name}.json"
    if cached.exists() and not refresh:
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
    action: Callable[[], object], what: str, delay: float, attempts: int
) -> object:
    for number in range(1, attempts + 1):
        try:
            value = action()
        except (ValueError, KeyError, SystemExit) as error:
            value = None
            print(f"warning: {what}: {error} (attempt {number}/{attempts})", file=sys.stderr)
        if value:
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
    online = ONLINE_RE.search(markdown)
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
        "online_stock": online.group("stock").strip() if online else "",
        "delivery": delivery.group("delivery").strip() if delivery else "",
        "url": url,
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


def next_store(cache: Path, refresh: bool) -> dict:
    """The shop picks the nearest market from coordinates; use it as the anchor."""
    query = (
        f"/api/stores-search?lat={HOME['lat']}&lng={HOME['lon']}"
        f"&user_lat={HOME['lat']}&user_lng={HOME['lon']}"
    )
    payload = api(
        f"stores-search-{HOME['lat']}-{HOME['lon']}",
        query,
        cache,
        refresh,
    )
    stores = payload.get("stores") or []
    if not stores:
        sys.exit(f"no market found near {HOME['name']}")
    store = min(stores, key=lambda entry: entry["distance"])
    return {
        "id": int(store["store_id"]),
        "name": store["display_name"],
        "zip": store["address"]["zipcode"],
        "lat": store["location"]["lat"],
        "lon": store["location"]["lng"],
    }


def store_details(store_id: int, cache: Path, refresh: bool) -> dict:
    payload = api(f"store-data-{store_id}", f"/api/store-data-compact?storeId={store_id}", cache, refresh)
    geo = payload["address"]["geolocation"]
    return {
        "id": store_id,
        "name": payload["display_name"],
        "zip": payload["address"]["zip"],
        "lat": geo["latitude"],
        "lon": geo["longitude"],
    }


def markets_near(reference: dict, cache: Path, refresh: bool, radius_km: float, delay: float, attempts: int) -> list[dict]:
    """Markets within ``radius_km`` of home, nearest first.

    The shop has no store list endpoint with a free radius, but the availability
    detail of any product lists every market in its radius, including those
    without stock. Ask it around the nearest market, which is home enough.
    """
    details = with_retries(
        lambda: api(
            f"availability-detail-{DEFAULT_URL.rsplit('/', 1)[-1]}-{reference['id']}-100",
            f"/api/product-availability/availability-detail/{DEFAULT_URL.rsplit('/', 1)[-1]}"
            f"?storeId={reference['id']}&searchRadius=100",
            cache,
            refresh,
        )["data"]["data"],
        "market list",
        delay,
        attempts,
    )

    markets = []
    for row in details:
        store_id = int(row["location_id"])
        # Only look up markets that can be within reach: the radius of the list
        # is measured from the reference market, not from home.
        if float(row["distance"]) - distance_km(HOME, reference) > radius_km:
            continue
        market = store_details(store_id, cache, refresh)
        market["distance_km"] = round(distance_km(HOME, market), 1)
        if market["distance_km"] <= radius_km:
            markets.append(market)
    print(len(markets), "markets within", radius_km, "km", file=sys.stderr)
    return sorted(markets, key=lambda market: market["distance_km"])


def availability(product_id: str, reference: dict, cache: Path, refresh: bool) -> dict:
    payload = api(
        f"availability-detail-{product_id}-{reference['id']}-100",
        f"/api/product-availability/availability-detail/{product_id}"
        f"?storeId={reference['id']}&searchRadius=100",
        cache,
        refresh,
    )
    return {int(row["location_id"]): row for row in payload["data"]["data"]}


def collect_variants(cache: Path, refresh: bool, delay: float, attempts: int) -> list[dict]:
    """Every wood has its own page, and each page lists the sizes its stock covers."""

    def wood_links() -> list[str]:
        text = fetch(DEFAULT_URL, cache, refresh)
        return [absolute(match.group("path")) for match in WOOD_LINK_RE.finditer(text)]

    pages = [DEFAULT_URL] + [url for url in wood_links() if url != DEFAULT_URL]
    variant_urls: list[str] = []
    for page in pages:
        def links(page=page) -> list[str]:
            return variant_links(fetch(page, cache, refresh))

        for url in with_retries(links, f"variants of {page}", delay, attempts):
            if url not in variant_urls:
                variant_urls.append(url)

    variants = []
    for url in variant_urls:
        def load(url=url) -> str:
            text = fetch(url, cache, refresh)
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


def write_csv(rows: list[dict], columns: list[str], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def german(value: float, digits: int = 2) -> str:
    return f"{value:.{digits}f}".replace(".", ",")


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


def replace_block(path: Path, start: str, end: str, block: str) -> None:
    text = path.read_text(encoding="utf-8")
    if start not in text or end not in text:
        sys.exit(f"{path} has no {start} / {end} block")
    head, rest = text.split(start, 1)
    tail = rest.split(end, 1)[1]
    path.write_text(head + block + tail, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--cache", default=DEFAULT_CACHE, help="directory for downloaded answers")
    parser.add_argument("--refresh", action="store_true", help="reload everything instead of the cache")
    parser.add_argument("--csv", default=DEFAULT_CSV, help="price CSV file to write")
    parser.add_argument("--availability", default=DEFAULT_AVAILABILITY_CSV, help="availability CSV file")
    parser.add_argument("--doc", default=DEFAULT_DOC, help="Markdown page whose blocks are replaced")
    parser.add_argument("--radius-km", type=float, default=50.0, help="market radius around home")
    parser.add_argument("--delay", type=float, default=5.0, help="seconds to wait before a retry")
    parser.add_argument("--attempts", type=int, default=3, help="tries per request")
    args = parser.parse_args()

    cache = Path(args.cache)
    retrieved = datetime.date.today()

    variants = collect_variants(cache, args.refresh, args.delay, args.attempts)
    reference = next_store(cache, args.refresh)
    markets = markets_near(reference, cache, args.refresh, args.radius_km, args.delay, args.attempts)

    stock = {}
    rows = []
    for variant in variants:
        by_market = with_retries(
            lambda variant=variant: availability(variant["id"], reference, cache, args.refresh),
            f"availability of {variant['id']}",
            args.delay,
            args.attempts,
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
    print(
        f"{len(variants)} variants, {len(markets)} markets; wrote {args.csv}, "
        f"{args.availability} and updated {args.doc}",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
