#!/usr/bin/env python3
"""Erzeugt die Kundenunterlagen für den Hackbrettständer.

Geschrieben werden:

* ``docs/rahmen-a.svg`` und ``docs/rahmen-b.svg`` – die beiden Rahmen in
  ihrer Ebene (true shape), bemaßt, im Maßstab 1:6
* ``docs/kunden-daten.typ`` – Stückliste, Beschläge, Materialkosten und
  Zeitangaben als Typst-Daten für ``docs/kundenzeichnung.typ``

Die Geometrie kommt aus denselben Kennzahlen wie das BenchUp-Modell
(``tools/build_model.py``), die Preise aus den vorhandenen Bauhaus-Listen.
So bleiben Zeichnung, Modell und Kalkulation an einer Quelle.

    python3 tools/make_kundenunterlagen.py
"""

from __future__ import annotations

import csv
import json
import math
import re
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from build_model import (
    AUFLAGE_ABSTAND,
    AUFLAGE_HINTEN,
    AUFLAGE_VORN,
    FUSS_UEBERSTAND,
    KLOTZ,
    MATERIAL_BREITE,
    MATERIAL_STAERKE,
    RAHMEN_HINTEN_BREITE,
    RAHMEN_VORN_BREITE,
    RIEGEL_LICHT_VORN,
    RIEGEL_UNTEN_HOEHE,
    rahmen_kennzahlen,
    schnittpunkt,
    vordere_riegel_hoehe,
)

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

SCALE = 1 / 6                 # Papier-Millimeter je Modell-Millimeter
WOOD_FILL = "#E8D3C7"
INK = "#222222"
GREY = "#555555"
DIM_FILL = "#8A5A3A"
BLOCK_STROKE = "#7A5A4A"
SHARP = "#B23A2B"

# Werkstattverbrauch, der in keiner Bauhaus-Liste steht. Die Pauschale deckt
# acht Dominos 6 x 40, Kette mit Haken, Leim, Hartöl und Schleifmittel ab.
# Auf 0 setzen, wenn dieses Material aus dem Werkstattbestand kommt.
VERBRAUCH_EUR = 12.00
VERBRAUCH_TEXT = (
    "Dominos 6 × 40, Kette mit Haken, Leim, Hartöl, Schleifmittel "
    "(Pauschale aus dem Werkstattbestand)"
)

# Erfahrungswert aus dem Bau: etwa ein Tag in der Werkstatt. BenchUp schätzt
# Verbindungen, Schleifen und die Ölschicht; Zuschnitt, Fräsen und Leimen
# sind darin nicht enthalten.
FERTIGUNG_STUNDEN = 8.0
DOMINO_COUNT = 8
BENCHUP_MIN_PER_DOMINO = 5


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def price_date(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    match = re.search(r"Stand:\s*(\d{4})-(\d{2})-(\d{2})", text)
    if not match:
        return "unbekannt"
    year, month, day = match.groups()
    return f"{day}.{month}.{year}"


def eur(value: float) -> str:
    return f"{value:.2f}".replace(".", ",") + " €"


def eur_whole(value: float) -> str:
    return f"{value:.0f} €"


def estimate_step(value: float) -> int:
    ladder = [
        (50, 5),
        (100, 10),
        (500, 50),
        (1000, 100),
        (5000, 500),
        (10000, 1000),
        (50000, 5000),
        (100000, 10000),
    ]
    for threshold, step in ladder:
        if value < threshold:
            return step
    step = 10000
    threshold = 100000
    while value >= threshold:
        step *= 10
        threshold *= 10
    return step


def round_estimate(value: float) -> float:
    """Auf den nächsten Schritt der Treppe aufrunden, nie abrunden.

    Ein Voranschlag darf nicht unter den Einzelposten liegen; 31,27 € ergibt
    deshalb 35 € und nicht 30 €. Der winzige Abzug fängt ein, dass eine Summe,
    die genau auf einem Schritt liegt, durch Gleitkomma knapp darüber fällt.
    """
    step = estimate_step(value)
    return math.ceil(value / step - 1e-9) * step


def num(value: float) -> str:
    text = f"{value:.2f}".rstrip("0").rstrip(".")
    return text.replace(".", ",")


def frames() -> list[dict]:
    E = FUSS_UEBERSTAND
    bt = MATERIAL_STAERKE
    th_f, h_vorn, ty_f, tz_f = rahmen_kennzahlen(
        0.0, AUFLAGE_VORN, AUFLAGE_ABSTAND + E, KLOTZ
    )
    th_r, h_hinten, ty_r, tz_r = rahmen_kennzahlen(
        AUFLAGE_ABSTAND, AUFLAGE_HINTEN, -E, 0.0
    )
    # Kreuzungshöhe wie in tools/build_model.py; daraus die lokale Höhe am Holm
    ty_f -= bt * math.cos(th_f)
    tz_f -= bt * math.sin(th_f)
    uf = (-math.sin(th_f), math.cos(th_f))
    ur = (-math.sin(th_r), math.cos(th_r))
    _, cz = schnittpunkt((ty_f, tz_f), uf, (ty_r, tz_r), ur)
    kreuzung_b = (cz - tz_f) / math.cos(th_f)
    kreuzung_a = (cz - tz_r) / math.cos(th_r)
    return [
        {
            "key": "A",
            "titel": "Rahmen A (hinten)",
            "breite": int(round(RAHMEN_HINTEN_BREITE)),
            "hoehe": int(round(h_hinten)),
            "klotz": False,
            "riegel_uk": int(round(vordere_riegel_hoehe())),
            "kreuzung_lokal": kreuzung_a,
        },
        {
            "key": "B",
            "titel": "Rahmen B (vorn)",
            "breite": int(round(RAHMEN_VORN_BREITE)),
            "hoehe": int(round(h_vorn)),
            "klotz": True,
            "riegel_uk": int(round(RIEGEL_UNTEN_HOEHE)),
            "kreuzung_lokal": kreuzung_b,
        },
    ]


def parts_for(frame: dict) -> list[dict]:
    width = frame["breite"]
    height = frame["hoehe"]
    board = int(round(MATERIAL_BREITE))
    rail_bottom = frame["riegel_uk"]
    rail_hint = f"zwischen den Holmen, Unterkante {rail_bottom} mm"
    if frame["key"] == "A":
        rail_hint += f" (im Ständer {int(round(RIEGEL_LICHT_VORN))} mm über dem Boden)"
    parts = [
        {
            "rahmen": frame["key"],
            "teil": "Traverse oben",
            "laenge": f"{width} mm",
            "querschnitt": f"{board} × {int(round(MATERIAL_STAERKE))} mm",
            "stueck": 1,
            "hinweis": "über die volle Rahmenbreite",
        },
        {
            "rahmen": frame["key"],
            "teil": "Holm",
            "laenge": f"{height - board} mm",
            "querschnitt": f"{board} × {int(round(MATERIAL_STAERKE))} mm",
            "stueck": 2,
            "hinweis": "links und rechts; Fußende auf Gehrung",
        },
        {
            "rahmen": frame["key"],
            "teil": "Riegel unten",
            "laenge": f"{width - 2 * board} mm",
            "querschnitt": f"{board} × {int(round(MATERIAL_STAERKE))} mm",
            "stueck": 1,
            "hinweis": rail_hint,
        },
    ]
    if frame["klotz"]:
        parts.append(
            {
                "rahmen": frame["key"],
                "teil": "Klotz",
                "laenge": f"{board} mm",
                "querschnitt": f"{board} × {int(round(MATERIAL_STAERKE))} mm",
                "stueck": 2,
                "hinweis": "hinter den Holmen, unter der Traverse; 40 × 40 mm Auflage",
            }
        )
    return parts


def costs() -> dict:
    wood_rows = read_csv(DOCS / "regalstollen-bauhaus.csv")
    wood = next(
        row
        for row in wood_rows
        if row["wood"] == "Buche"
        and float(row["width_mm"]) == 19.0
        and float(row["thickness_mm"]) == 43.0
    )
    wood_pieces = 3
    wood_total = float(wood["price_eur"]) * wood_pieces

    hardware_rows = [
        row
        for row in read_csv(DOCS / "beschlaege-bauhaus.csv")
        if row["used"].strip().lower() == "true"
    ]
    hardware_total = sum(float(row["cost_per_stand_eur"]) for row in hardware_rows)
    total = wood_total + hardware_total + VERBRAUCH_EUR

    return {
        "wood_pieces": wood_pieces,
        "wood_price": float(wood["price_eur"]),
        "wood_total": wood_total,
        "hardware": hardware_rows,
        "hardware_total": hardware_total,
        "consumables": VERBRAUCH_EUR,
        "total": total,
        "date": price_date(DOCS / "regalstollen-bauhaus.md"),
    }


def duration(minutes: float) -> str:
    if minutes < 10:
        return f"{num(minutes)} min"
    if minutes < 60:
        return f"{minutes:.0f} min"
    hours = minutes / 60
    if abs(hours - round(hours)) < 0.05:
        return f"{round(hours)} h"
    return f"{hours:.1f}".replace(".", ",") + " h"


def benchup_estimate() -> dict | None:
    try:
        result = subprocess.run(
            ["benchup", "call", "hackbrettstaender.bup", "get_estimate", "{}"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        data = json.loads(result.stdout)
        return data if data.get("ok") else None
    except (OSError, subprocess.CalledProcessError, json.JSONDecodeError):
        return None


def time_data() -> dict:
    rows = read_csv(DOCS / "zeiterfassung.csv")
    recorded = sum(float(row["hours"]) for row in rows)
    estimate = benchup_estimate()
    if estimate:
        total = estimate["total"]
        work = total["work_minutes"]
        wait = total["wait_minutes"]
        finishing = estimate.get("finishing", [])
        joinery = estimate.get("joinery", [])
        joinery_minutes = sum(row["work_minutes"] for row in joinery)
        sanding_minutes = sum(
            row["work_minutes"]
            for row in finishing
            if row["task"].startswith("Sanding")
        )
        oil_minutes = sum(
            row["work_minutes"]
            for row in finishing
            if not row["task"].startswith("Sanding")
        )
        detail = (
            f"{duration(joinery_minutes)} Dominos, "
            f"{duration(sanding_minutes)} Schleifen"
        )
        if oil_minutes:
            detail += f", {duration(oil_minutes)} Öl"
        finished = estimate.get("finished_boards", 0)
    else:
        work = DOMINO_COUNT * BENCHUP_MIN_PER_DOMINO
        wait = 0.0
        detail = f"{duration(work)} Dominos"
        finished = 0
    return {
        "recorded": recorded,
        "build": FERTIGUNG_STUNDEN,
        "work": work,
        "wait": wait,
        "finished": finished,
        "detail": detail,
    }


class Sheet:
    """Ein SVG-Blatt in Papier-Millimetern; Modellkoordinaten werden 1:6
    abgebildet und die y-Achse für SVG umgedreht."""

    def __init__(self, frame: dict) -> None:
        self.frame = frame
        self.W = frame["breite"]
        self.H = frame["hoehe"]
        self.ml, self.mr, self.mt, self.mb = 34.0, 26.0, 24.0, 46.0
        self.ox, self.oy = self.ml, self.mt
        self.w = self.W * SCALE
        self.h = self.H * SCALE
        self.total_w = self.w + self.ml + self.mr
        self.total_h = self.h + self.mt + self.mb
        self.items: list[str] = []

    def X(self, x: float) -> float:
        return self.ox + x * SCALE

    def Y(self, y: float) -> float:
        return self.oy + (self.H - y) * SCALE

    def line(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        stroke: str = INK,
        width: float = 0.3,
        dash: str | None = None,
    ) -> None:
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(
            f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
            f'stroke="{stroke}" stroke-width="{width:.2f}"{dash_attr} '
            f'stroke-linecap="round"/>'
        )

    def rect(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        fill: str = "none",
        stroke: str = INK,
        width: float = 0.35,
        dash: str | None = None,
    ) -> None:
        x = self.X(min(x1, x2))
        y = self.Y(max(y1, y2))
        w = abs(self.X(x2) - self.X(x1))
        h = abs(self.Y(y1) - self.Y(y2))
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(
            f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{width:.2f}"{dash_attr}/>'
        )

    def text(
        self,
        x: float,
        y: float,
        value: str,
        size: float = 3.0,
        anchor: str = "middle",
        weight: str = "normal",
        fill: str = INK,
        rotate: float | None = None,
    ) -> None:
        transform = (
            f' transform="rotate({rotate:.2f} {x:.2f} {y:.2f})"'
            if rotate is not None
            else ""
        )
        self.items.append(
            f'<text x="{x:.2f}" y="{y:.2f}" font-family="IBM Plex Sans, Helvetica, Arial, sans-serif" '
            f'font-size="{size:.2f}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" dominant-baseline="middle"{transform}>'
            f"{escape(value)}</text>"
        )

    def arrow(self, x: float, y: float, angle: float, size: float = 2.0) -> None:
        a = math.radians(angle)
        for offset in (-0.42, 0.42):
            self.line(
                x,
                y,
                x + size * math.cos(a + offset),
                y + size * math.sin(a + offset),
                width=0.28,
            )

    def dim_h(
        self,
        x1: float,
        x2: float,
        y_measure: float,
        offset: float,
        label: str,
        text_gap: float = 4.0,
    ) -> None:
        xa, xb = self.X(x1), self.X(x2)
        ym = self.Y(y_measure)
        yl = ym + offset
        for xp in (xa, xb):
            self.line(
                xp,
                ym,
                xp,
                yl + math.copysign(2.0, offset) if offset else yl,
                stroke=GREY,
                width=0.22,
            )
        self.line(xa, yl, xb, yl, width=0.28)
        self.arrow(xa, yl, 180)
        self.arrow(xb, yl, 0)
        if offset:
            ty = yl + (text_gap if offset > 0 else -text_gap)
        else:
            ty = yl - text_gap
        self.text((xa + xb) / 2, ty, label, size=3.0)

    def dim_v(
        self,
        y1: float,
        y2: float,
        x_measure: float,
        offset: float,
        label: str,
        text_gap: float = 4.0,
    ) -> None:
        xm = self.X(x_measure)
        xl = xm + offset
        ya, yb = self.Y(y1), self.Y(y2)
        for yp in (ya, yb):
            self.line(
                xm,
                yp,
                xl + math.copysign(2.0, offset) if offset else xl,
                yp,
                stroke=GREY,
                width=0.22,
            )
        self.line(xl, ya, xl, yb, width=0.28)
        self.arrow(xl, min(ya, yb), -90)
        self.arrow(xl, max(ya, yb), 90)
        tx = xl + (text_gap if offset > 0 else -text_gap)
        self.text(tx, (ya + yb) / 2, label, size=3.0, rotate=-90)

    def svg(self) -> str:
        body = "\n  ".join(self.items)
        return (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{self.total_w:.2f}mm" height="{self.total_h:.2f}mm" '
            f'viewBox="0 0 {self.total_w:.2f} {self.total_h:.2f}">\n'
            f"  <rect x=\"0\" y=\"0\" width=\"{self.total_w:.2f}\" "
            f'height="{self.total_h:.2f}" fill="#ffffff"/>\n'
            f"  {body}\n"
            "</svg>\n"
        )


def domino_rects(W: int, H: int, board: int, rail_bottom: float) -> list[tuple]:
    """Die vier Dominos eines Rahmens in der Rahmenebene: 40 mm lang,
    20 mm breit. Oben senkrecht, unten waagerecht."""
    top = H - board
    top_x = 20
    bottom_y = rail_bottom + 20
    return [
        (top_x - 10, top - 20, top_x + 10, top + 20),
        (W - top_x - 10, top - 20, W - top_x + 10, top + 20),
        (board - 20, bottom_y - 10, board + 20, bottom_y + 10),
        (W - board - 20, bottom_y - 10, W - board + 20, bottom_y + 10),
    ]


def render_frame(frame: dict, path: Path) -> None:
    sheet = Sheet(frame)
    W, H = sheet.W, sheet.H
    board = int(round(MATERIAL_BREITE))
    rail_bottom = frame["riegel_uk"]
    rail_top = rail_bottom + board
    holm_top = H - board

    # Die vier Bauteile des Rahmens; die Klötze liegen dahinter.
    sheet.rect(0, 0, board, holm_top, fill=WOOD_FILL, width=0.4)
    sheet.rect(W - board, 0, W, holm_top, fill=WOOD_FILL, width=0.4)
    sheet.rect(0, holm_top, W, H, fill=WOOD_FILL, width=0.4)
    sheet.rect(board, rail_bottom, W - board, rail_top, fill=WOOD_FILL, width=0.4)

    if frame["klotz"]:
        for x1 in (0, W - board):
            sheet.rect(
                x1,
                H - 2 * board,
                x1 + board,
                H - board,
                fill="none",
                stroke=BLOCK_STROKE,
                width=0.3,
                dash="1.6 1.2",
            )
        sheet.text(
            sheet.X(W / 2),
            sheet.Y(H - 62),
            "2 Klötze 40 × 40 dahinter",
            size=2.8,
            fill=BLOCK_STROKE,
        )

    for x1, y1, x2, y2 in domino_rects(W, H, board, rail_bottom):
        sheet.rect(
            x1,
            y1,
            x2,
            y2,
            fill="none",
            stroke=DIM_FILL,
            width=0.3,
            dash="1.4 1.1",
        )
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        sheet.line(sheet.X(cx - 3), sheet.Y(cy), sheet.X(cx + 3), sheet.Y(cy),
                   stroke=DIM_FILL, width=0.2)
        sheet.line(sheet.X(cx), sheet.Y(cy - 3), sheet.X(cx), sheet.Y(cy + 3),
                   stroke=DIM_FILL, width=0.2)

    # Rot markierte Zonen: nach dem Verleimen abkleben und scharf lassen.
    def sharp(x1, y1, x2, y2):
        sheet.line(sheet.X(x1), sheet.Y(y1), sheet.X(x2), sheet.Y(y2),
                   stroke=SHARP, width=0.55)

    t = 12.0
    ht = holm_top
    rt = rail_top
    rb = rail_bottom
    c = frame["kreuzung_lokal"]
    # Obere Fuge: 12 mm vor der Fuge an beiden Holm-Laengskanten,
    # und auf der Traversen-Unterkante die Fuge + 12 mm in die Oeffnung.
    for x in (0, board, W - board, W):
        sharp(x, ht - t, x, ht)
    sharp(0, ht, board + t, ht)
    sharp(W - board - t, ht, W, ht)
    # Untere Fuge: 12 mm vor der Fuge am Riegel und beiderseits am Holm.
    sharp(board, rt, board + t, rt)
    sharp(W - board - t, rt, W - board, rt)
    sharp(board, rb, board + t, rb)
    sharp(W - board - t, rb, W - board, rb)
    sharp(board, rt, board, rt + t)
    sharp(board, rb - t, board, rb)
    sharp(W - board, rt, W - board, rt + t)
    sharp(W - board, rb - t, W - board, rb)
    # Kreuzung: 60 mm um den Kreuzungspunkt auf der Holm-Innenkante.
    sharp(board, c - 30, board, c + 30)
    sharp(W - board, c - 30, W - board, c + 30)

    # Bemaßung: außen Breite/Höhe, links die Holmlänge, innen Riegelmaße.
    sheet.dim_h(0, W, 0, 17, f"{W}")
    sheet.dim_v(0, H, W, 17, f"{H}")
    sheet.dim_v(0, holm_top, 0, -12, f"{holm_top}")
    sheet.dim_v(0, rail_bottom, board, 10, f"{rail_bottom}")
    sheet.dim_h(board, W - board, rail_top, -8, f"{W - 2 * board}")
    sheet.dim_v(rail_bottom, rail_top, W - board, -10, f"{board}")
    sheet.dim_h(0, board, H / 2, 0, f"{board}", text_gap=3.2)

    # Kopfzeile und Maßstabsangabe.
    sheet.text(sheet.ox, 6, frame["titel"], size=4.2, anchor="start", weight="bold")
    sheet.text(
        sheet.ox,
        11,
        f"Außen {W} × {H} mm · Teile {board} × "
        f"{int(round(MATERIAL_STAERKE))} mm",
        size=2.8,
        anchor="start",
        fill=GREY,
    )
    sheet.text(sheet.total_w - sheet.mr, 6, "M 1:6", size=3.0,
               anchor="end", weight="bold")
    sheet.text(sheet.total_w - sheet.mr, 14, "Maße in mm", size=2.6,
               anchor="end", fill=GREY)

    # Legende der Abklebzonen
    ls = 2.1
    y1 = sheet.total_h - 16.0
    y2 = sheet.total_h - 11.5
    y3 = sheet.total_h - 7.0
    sheet.line(sheet.ml, y1, sheet.ml + 5, y1, stroke=SHARP, width=0.7)
    sheet.text(sheet.ml + 7, y1,
               "Rot: nach dem Verleimen abkleben – scharf lassen.",
               size=ls, anchor="start")
    sheet.text(sheet.ml, y2,
               "12 mm beiderseits jeder Stoßfuge, 60 mm um die Kreuzung.",
               size=ls, anchor="start")
    sheet.text(sheet.ml, y3,
               "Alle übrigen Längskanten R3; Fußgehrung nur entgraten.",
               size=ls, anchor="start", fill=GREY)

    path.write_text(sheet.svg(), encoding="utf-8")
    print(f"{path.relative_to(ROOT)}: {sheet.total_w:.1f} × {sheet.total_h:.1f} mm")


def typst_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def write_data(frames_data: list[dict], parts: list[dict], cost: dict,
               timings: dict, path: Path) -> None:
    lines: list[str] = [
        "// Erzeugt von tools/make_kundenunterlagen.py – nicht von Hand ändern.",
        "",
        f"#let preisstand = {typst_string(cost['date'])}",
        "",
        "#let rahmen = (",
    ]
    for frame in frames_data:
        lines.extend(
            [
                "  (",
                f"    key: {typst_string(frame['key'])},",
                f"    titel: {typst_string(frame['titel'])},",
                f"    breite: {frame['breite']},",
                f"    hoehe: {frame['hoehe']},",
                f"    klotz: {'true' if frame['klotz'] else 'false'},",
                f"    riegel_uk: {frame['riegel_uk']},",
                "  ),",
            ]
        )
    lines.extend([")", "", "#let teile = ("])
    for part in parts:
        lines.extend(
            [
                "  (",
                f"    rahmen: {typst_string(part['rahmen'])},",
                f"    teil: {typst_string(part['teil'])},",
                f"    laenge: {typst_string(part['laenge'])},",
                f"    querschnitt: {typst_string(part['querschnitt'])},",
                f"    stueck: {part['stueck']},",
                f"    hinweis: {typst_string(part['hinweis'])},",
                "  ),",
            ]
        )
    lines.extend([")", "", "#let kosten = ("])
    cost_rows = [
        (
            "Holz",
            f"{cost['wood_pieces']} × Buchen-Regelstollen 2,5 m, "
            f"19 × 43 mm, auf 40 × 18 mm gehobelt (inkl. Verschnitt)",
            eur(cost["wood_total"]),
            True,
        ),
        (
            "Beschläge",
            "Gewindestange M8, Kunststoff- und Unterlegscheiben, Stoppmuttern",
            eur(cost["hardware_total"]),
            True,
        ),
        (
            "Werkstattverbrauch",
            VERBRAUCH_TEXT,
            eur(cost["consumables"]),
            False,
        ),
    ]
    for posten, detail, summe, belegt in cost_rows:
        lines.extend(
            [
                "  (",
                f"    posten: {typst_string(posten)},",
                f"    detail: {typst_string(detail)},",
                f"    summe: {typst_string(summe)},",
                f"    belegt: {'true' if belegt else 'false'},",
                "  ),",
            ]
        )
    lines.extend(
        [
            ")",
            "",
            f"#let kosten_summe = {typst_string(eur_whole(round_estimate(cost['total'])))}",
            f"#let kosten_exakt = {typst_string(eur(cost['total']))}",
            f"#let kosten_rundung = {typst_string(eur_whole(estimate_step(cost['total'])))}",
            f"#let kosten_belegt = {typst_string(eur(cost['wood_total'] + cost['hardware_total']))}",
            "",
            "#let beschlaege = (",
        ]
    )
    for row in cost["hardware"]:
        amount = num(float(row["amount_per_stand"]))
        unit = row["amount_unit"].strip()
        if row["purpose"] == "Bolzen":
            menge = "2 × 110 mm"
        elif unit.lower().startswith("stk"):
            menge = f"{amount} Stk."
        else:
            menge = f"{amount} {unit}"
        lines.extend(
            [
                "  (",
                f"    posten: {typst_string(row['purpose'])},",
                f"    produkt: {typst_string(row['product'])},",
                f"    menge: {typst_string(menge)},",
                f"    kosten: {typst_string(eur(float(row['cost_per_stand_eur'])))},",
                "  ),",
            ]
        )
    lines.extend(
        [
            ")",
            "",
            f"#let stunden_bisher = {typst_string(num(timings['recorded']))}",
            f"#let stunden_fertigung = {typst_string(num(timings['build']))}",
            f"#let modell_arbeit = {typst_string(duration(timings['work']))}",
            f"#let modell_trocknung = {typst_string(duration(timings['wait']))}",
            f"#let modell_detail = {typst_string(timings['detail'])}",
            f"#let modell_fertig = {typst_string(str(timings['finished']))}",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"{path.relative_to(ROOT)} geschrieben")


def main() -> None:
    frames_data = frames()
    parts: list[dict] = []
    for frame in frames_data:
        parts.extend(parts_for(frame))

    cost = costs()
    timings = time_data()

    render_frame(frames_data[0], DOCS / "rahmen-a.svg")
    render_frame(frames_data[1], DOCS / "rahmen-b.svg")
    write_data(frames_data, parts, cost, timings, DOCS / "kunden-daten.typ")

    print(
        f"Material: {eur(cost['wood_total'])} Holz + "
        f"{eur(cost['hardware_total'])} Beschläge + "
        f"{eur(cost['consumables'])} Verbrauch = {eur(cost['total'])}"
    )
    print(
        f"Zeit: {num(timings['recorded'])} h erfasst, "
        f"ca. {num(timings['build'])} h Fertigung, "
        f"BenchUp {duration(timings['work'])} Arbeit + "
        f"{duration(timings['wait'])} Trocknung"
    )


if __name__ == "__main__":
    main()
