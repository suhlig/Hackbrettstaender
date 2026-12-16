#!/usr/bin/env python3
"""Erzeugt die Kundenunterlagen für den Hackbrettständer.

Geschrieben werden:

* ``docs/rahmen-a.svg`` und ``docs/rahmen-b.svg`` – die beiden Rahmen in
  ihrer Ebene (true shape), nach DIN 919-1 bemaßt, im Maßstab 1:5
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

from build_model import (
    AUFLAGE_ABSTAND,
    AUFLAGE_HINTEN,
    AUFLAGE_VORN,
    DOMINO_ANZAHL,
    DOMINO_BREITE,
    DOMINO_DICKE,
    DOMINO_EINBIND_TIEFE,
    DOMINO_LAENGE,
    DOMINO_SCHLITZ_TIEFE,
    KANTEN_RADIUS,
    KLOTZ,
    KREUZUNG_SCHARF,
    MATERIAL_BREITE,
    MATERIAL_STAERKE,
    RAHMEN_HINTEN_BREITE,
    RAHMEN_VORN_BREITE,
    RIEGEL_LICHT_VORN,
    RIEGEL_UNTEN_HOEHE,
    ROH_BREITE,
    ROH_STAERKE,
    STOCK_LANG,
    STOLLEN_ANZAHL,
    fussversatz,
    massdaten,
    rahmen_daten,
    rahmen_kennzahlen,
    schnittpunkt,
    vordere_riegel_hoehe,
)
from variante import ausgabe_docs, bup_datei
from din_zeichnung import (
    BORDER,
    DASH_HIDDEN,
    H_DIM,
    H_NOTE,
    THICK,
    THIN,
    DinSheet,
)

ROOT = Path(__file__).resolve().parent.parent
QUELLE = ROOT / "docs"
DOCS = ausgabe_docs()

SCALE = 1 / 5                 # Papier-Millimeter je Modell-Millimeter (DIN 1:5)

# Werkstattverbrauch, der in keiner Bauhaus-Liste steht. Die Pauschale deckt
# acht Dominos 6 x 40, Kette mit Haken, Leim, Hartöl und Schleifmittel ab.
# Auf 0 setzen, wenn dieses Material aus dem Werkstattbestand kommt.
VERBRAUCH_EUR = 12.00
VERBRAUCH_TEXT = (
    f"Dominos {DOMINO_DICKE:.0f} × {DOMINO_LAENGE:.0f}, Kette mit Haken, Leim, "
    "Hartöl, Schleifmittel (Pauschale aus dem Werkstattbestand)"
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
    """Rahmenmaße für Stückliste, Etiketten und Zeichnungen.

    Die Geometrie rechnet allein ``tools/build_model.py``; hier werden nur
    die gerundeten Fertigmaße und die Kreuzungslage für die Unterlagen
    zusammengestellt.
    """
    out = []
    for f in rahmen_daten():
        out.append({
            "key": f["key"],
            "titel": f["titel"],
            "breite": f["breite_rund"],
            "hoehe": f["hoehe_rund"],
            "klotz": f["klotz"],
            "riegel_uk": f["riegel_uk_rund"],
            "kreuzung_lokal": f["kreuzung_lokal"],
        })
    return out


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
                "hinweis": f"hinter den Holmen, unter der Traverse; {KLOTZ:.0f} × {KLOTZ:.0f} mm Auflage",
            }
        )
    return parts


def costs() -> dict:
    wood_rows = read_csv(QUELLE / "regalstollen-bauhaus.csv")
    wood = next(
        row
        for row in wood_rows
        if row["wood"] == "Buche"
        and float(row["width_mm"]) == ROH_STAERKE
        and float(row["thickness_mm"]) == ROH_BREITE
    )
    wood_pieces = STOLLEN_ANZAHL
    wood_total = float(wood["price_eur"]) * wood_pieces

    hardware_rows = [
        row
        for row in read_csv(QUELLE / "beschlaege-bauhaus.csv")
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
        "date": price_date(QUELLE / "regalstollen-bauhaus.md"),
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
            ["benchup", "call", str(bup_datei()), "get_estimate", "{}"],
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
    rows = read_csv(QUELLE / "zeiterfassung.csv")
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


def domino_rects(W: int, H: int, board: int, rail_bottom: float) -> list[tuple]:
    """Die vier Domino-Taschen eines Rahmens in der Rahmenebene.

    Gezeichnet ist die gesamte Tasche über beide Teile: 40 mm lang (je 20 mm
    in jedem Teil) und 20 mm breit. Oben senkrecht, unten waagerecht.
    """
    half_len = DOMINO_LAENGE / 2.0
    half_w = DOMINO_BREITE / 2.0
    top = H - board
    top_x = board / 2.0
    bottom_y = rail_bottom + DOMINO_EINBIND_TIEFE
    return [
        (top_x - half_w, top - half_len, top_x + half_w, top + half_len),
        (W - top_x - half_w, top - half_len, W - top_x + half_w, top + half_len),
        (board - half_len, bottom_y - half_w, board + half_len, bottom_y + half_w),
        (W - board - half_len, bottom_y - half_w, W - board + half_len, bottom_y + half_w),
    ]


def render_frame(frame: dict, path: Path) -> None:
    """Ein Rahmen in seiner Ebene, DIN-gerecht bemaßt (DIN 919-1), M 1:5."""
    sheet = DinSheet(150.0, 238.0)
    sheet.sheet_border(BORDER)
    W, H = frame["breite"], frame["hoehe"]
    board = int(round(MATERIAL_BREITE))
    rail_bottom = frame["riegel_uk"]
    rail_top = rail_bottom + board
    holm_top = H - board
    m = massdaten()

    # Zeichenbereich: die breitere Rahmenbreite bestimmt die Spaltenbreite,
    # der schmalere Rahmen wird darin zentriert.
    area_w = max(RAHMEN_VORN_BREITE, RAHMEN_HINTEN_BREITE) * SCALE
    ox = 26.0 + (area_w - W * SCALE) / 2.0
    oy = 20.0

    def X(x: float) -> float:
        return ox + x * SCALE

    def Y(y: float) -> float:
        return oy + (H - y) * SCALE

    # --- Sichtbare Kanten (breite Volllinie) --------------------------------
    sheet.polygon([(X(0), Y(0)), (X(W), Y(0)), (X(W), Y(H)), (X(0), Y(H))],
                  fill="#ffffff", width=THICK)
    # Stoßfuge Holm / Traverse und die Innenkanten der Holme
    sheet.line((X(0), Y(holm_top)), (X(W), Y(holm_top)), width=THICK)
    sheet.line((X(board), Y(0)), (X(board), Y(holm_top)), width=THICK)
    sheet.line((X(W - board), Y(0)), (X(W - board), Y(holm_top)), width=THICK)
    # Untere Strebe zwischen den Holmen
    sheet.line((X(board), Y(rail_bottom)), (X(W - board), Y(rail_bottom)), width=THICK)
    sheet.line((X(board), Y(rail_top)), (X(W - board), Y(rail_top)), width=THICK)
    sheet.line((X(board), Y(rail_bottom)), (X(board), Y(rail_top)), width=THICK)
    sheet.line((X(W - board), Y(rail_bottom)), (X(W - board), Y(rail_top)), width=THICK)

    # --- Verdeckte Kanten: Klötze und Domino-Taschen ------------------------
    if frame["klotz"]:
        for x1 in (0, W - board):
            sheet.rect(X(x1), Y(H - board), X(x1 + board), Y(H - 2 * board),
                       fill="none", width=THIN, dash=DASH_HIDDEN)

    for x1, y1, x2, y2 in domino_rects(W, H, board, rail_bottom):
        sheet.rect(X(x1), Y(y2), X(x2), Y(y1),
                   fill="none", width=THIN, dash=DASH_HIDDEN)
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        arm = 6.0
        sheet.line((X(cx - arm), Y(cy)), (X(cx + arm), Y(cy)), width=THIN)
        sheet.line((X(cx), Y(cy - arm)), (X(cx), Y(cy + arm)), width=THIN)

    # --- Maßlinien (schmale Volllinien, 45°-Schrägstrich) -------------------
    # Gesamtbreite oben
    sheet.dim_h((X(0), Y(H)), (X(W), Y(H)), oy - 10.0, str(W), h=H_DIM)
    # Kettenmaß unten: Holm, lichte Weite (Riegel), Holm
    sheet.dim_chain_h(
        [(X(0), Y(0)), (X(board), Y(0)), (X(W - board), Y(0)), (X(W), Y(0))],
        Y(0) + 10.0,
        [str(board), str(W - 2 * board), str(board)],
        h=H_DIM,
    )
    # Links: Holmlänge und obere Traverse
    sheet.dim_chain_v(
        [(X(0), Y(0)), (X(0), Y(holm_top)), (X(0), Y(H))],
        X(0) - 10.0,
        [str(holm_top), str(board)],
        h=H_DIM,
    )
    # Rechts innen: Riegelunterkante und -höhe; rechts außen: Gesamthöhe
    sheet.dim_chain_v(
        [(X(W), Y(0)), (X(W), Y(rail_bottom)), (X(W), Y(rail_top))],
        X(W) + 10.0,
        [str(rail_bottom), str(board)],
        h=H_DIM,
    )
    sheet.dim_v((X(W), Y(0)), (X(W), Y(H)), X(W) + 18.0, str(H), h=H_DIM)

    # --- Abklebzone an der Holm-Innenkante: 60 mm um die Kreuzung ----------
    c = frame["kreuzung_lokal"]
    half = KREUZUNG_SCHARF / 2.0
    x_dim_zone = X(board) + 10.0
    sheet.dim_v((X(board), Y(c - half)), (X(board), Y(c + half)),
                x_dim_zone, m["kreuzung_scharf"], h=H_DIM)

    # --- Hinweise im Rahmenfeld ---------------------------------------------
    nx = X(board) + 12.0
    ny = Y(holm_top) + 10.0
    max_chars = max(20, int(((W - 2 * board) * SCALE - 12.0) / (H_NOTE * 0.56)))
    lines = [
        f"Werkstoff: Buche Leimholz, Querschnitt {board} × {int(round(MATERIAL_STAERKE))} mm",
        f"{DOMINO_ANZAHL // 2} Ecken je Rahmen: Domino {DOMINO_DICKE:.0f} × "
        f"{DOMINO_LAENGE:.0f} mm, {DOMINO_EINBIND_TIEFE:.0f} mm in jedem Teil, "
        f"{DOMINO_SCHLITZ_TIEFE:.0f} mm tief",
        f"Kreuzungszone: je Holm {KREUZUNG_SCHARF:.0f} mm um die Kreuzung scharf "
        f"(Mitte {m['kreuzung_lokal_' + frame['key'].lower()]} mm vom Fuß)",
        f"Fußgehrung: Sägeblatt {m['saege_' + frame['key'].lower()]}° "
        f"(Rahmenneigung {m['neigung_' + frame['key'].lower()]}°)",
    ]
    if frame["klotz"]:
        lines.insert(3, f"2 Klötze {KLOTZ:.0f} × {KLOTZ:.0f} mm hinter den Holmen "
                        "unter der Traverse")

    wrapped: list[str] = []
    for line in lines:
        words = line.split()
        current = ""
        for word in words:
            test = (current + " " + word).strip()
            if len(test) > max_chars and current:
                wrapped.append(current)
                current = word
            else:
                current = test
        if current:
            wrapped.append(current)
    for i, line in enumerate(wrapped):
        sheet.text(nx, ny + i * 4.2, line, h=H_NOTE, anchor="start")

    # --- Schriftfeld --------------------------------------------------------
    sheet.title_block(
        150.0 - BORDER - 85.0, 238.0 - BORDER - 24.0, 85.0, 24.0,
        title=frame["titel"], number=f"HBS-0{1 if frame['key'] == 'A' else 2}",
        scale="1:5", material=f"Buche {board} × {int(round(MATERIAL_STAERKE))} mm",
    )

    sheet.save(path)
    print(f"{path.relative_to(ROOT)}: 1:5, DIN 919-1 (DIN EN ISO 128), "
          f"{sheet.width:.0f} × {sheet.height:.0f} mm")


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
            f"{cost['wood_pieces']} × Buchen-Regalstollen {num(STOCK_LANG / 1000)} m, "
            f"{ROH_STAERKE:.0f} × {ROH_BREITE:.0f} mm, auf "
            f"{MATERIAL_BREITE:.0f} × {MATERIAL_STAERKE:.0f} mm gehobelt (inkl. Verschnitt)",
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
            menge = f"2 × {massdaten()['bolzen_len']} mm"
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
    DOCS.mkdir(parents=True, exist_ok=True)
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
