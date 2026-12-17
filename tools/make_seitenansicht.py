#!/usr/bin/env python3
"""Erzeugt die DIN-gerechte Seitenansicht ``docs/seite.svg``.

Die Zeichnung entspricht im Aufbau dem 1:1-Aufriss (Seitenansicht des
X-Bocks), ist aber nach DIN 919-1 (Technische Zeichnungen – Holzverarbeitung)
mit den Linienarten und der Bemaßung nach DIN EN ISO 128 / DIN 406 gezeichnet:
breite Volllinien für sichtbare Kanten, schmale Strichlinien für verdeckte,
Strichpunktlinien für Mittellinien, 45°-Schrägstriche an den Maßlinien und
Schriftfeld unten rechts. Maßstab 1:5 (DIN ISO 5455).

Alle Maße und Koordinaten kommen aus ``tools/build_model.py``.

    python3 tools/make_seitenansicht.py
"""
from __future__ import annotations

import math
from pathlib import Path

from build_model import (
    BOHRUNG_DURCHMESSER,
    KLOTZ,
    MATERIAL_BREITE,
    MATERIAL_STAERKE,
    massdaten,
    seitenansicht_daten,
)
from variante import anzeige_name, ausgabe_docs
from din_zeichnung import (
    BORDER,
    DASH_ADJACENT,
    DASH_HIDDEN,
    H_DIM,
    THICK,
    THIN,
    DinSheet,
)

ROOT = Path(__file__).resolve().parent.parent
OUT = ausgabe_docs() / "seite.svg"
SCALE = 1 / 5  # M 1:5


def render(path: Path) -> None:
    d = seitenansicht_daten()
    m = massdaten()

    sheet = DinSheet(150.0, 238.0)
    sheet.sheet_border(BORDER)

    # Ansicht von links: Bild-x = -y (Modell), Bild-z = z.
    xmin_m = -d["stellen_y_max"]
    xmax_m = -d["stellen_y_min"]
    zmax = d["stellen_z_max"]
    content_left = 38.0
    content_top = 20.0
    width_paper = (xmax_m - xmin_m) * SCALE
    ground_y = content_top + zmax * SCALE

    def Xm(xm: float) -> float:
        return content_left + (xm - xmin_m) * SCALE

    def Ym(zm: float) -> float:
        return content_top + (zmax - zm) * SCALE

    def M(y: float, z: float) -> tuple[float, float]:
        """Modell-Seitenriss (y, z) -> Papier (Ansicht von links)."""
        return Xm(-y), Ym(z)

    # --- Bodenlinie mit Schraffur -------------------------------------------
    sheet.line((content_left - 22.0, ground_y),
               (content_left + width_paper + 20.0, ground_y), width=THIN)
    x = content_left - 18.0
    while x <= content_left + width_paper + 16.0:
        sheet.line((x, ground_y), (x - 2.6, ground_y + 2.6), width=THIN)
        x += 4.0

    # --- Rahmen A (hinten) und B (vorn), Draufsicht von links ---------------
    sheet.polygon([M(*p) for p in d["poly_a"]], fill="#ffffff", width=THICK)
    sheet.polyline([M(*p) for p in d["riegel_a"]], width=THIN,
                   dash=DASH_HIDDEN, close=True)
    sheet.polygon([M(*p) for p in d["poly_b"]], fill="#ffffff", width=THICK)
    sheet.polyline([M(*p) for p in d["riegel_b"]], width=THIN,
                   dash=DASH_HIDDEN, close=True)
    sheet.polygon([M(*p) for p in d["klotz"]], fill="#ffffff", width=THICK)

    # --- Brettauflage als angrenzendes Teil (Strich-Zweipunktlinie) ---------
    p_hinten = M(*d["auflage_hinten"])
    p_vorn = M(*d["auflage_vorn"])
    dx, dy = p_vorn[0] - p_hinten[0], p_vorn[1] - p_hinten[1]
    length = math.hypot(dx, dy)
    ux, uy = dx / length, dy / length
    sheet.line((p_hinten[0] - ux * 7.0, p_hinten[1] - uy * 7.0),
               (p_vorn[0] + ux * 7.0, p_vorn[1] + uy * 7.0),
               width=THIN, dash=DASH_ADJACENT)

    # --- Kreuzung: Mittellinienkreuz und verdeckte Bohrung ------------------
    p_kreuz = M(*d["kreuzung"])
    r_bohr = (BOHRUNG_DURCHMESSER / 2.0) * SCALE
    sheet.circle(p_kreuz, r_bohr, width=THIN, dash=DASH_HIDDEN)
    arm = 3.5
    sheet.line((p_kreuz[0] - arm, p_kreuz[1]), (p_kreuz[0] + arm, p_kreuz[1]),
               width=THIN)
    sheet.line((p_kreuz[0], p_kreuz[1] - arm), (p_kreuz[0], p_kreuz[1] + arm),
               width=THIN)

    # --- Höhenmaße: 800 hinten, 710 vorn, 353 Kreuzung ----------------------
    x_left = content_left - 10.0
    sheet.dim_v(p_hinten, (p_hinten[0], ground_y), x_left,
                m["auflage_hinten"], h=H_DIM)

    x_right = content_left + width_paper + 10.0
    sheet.dim_v(p_vorn, (p_vorn[0], ground_y), x_right,
                m["auflage_vorn"], h=H_DIM)

    x_353 = p_kreuz[0] + 5.0
    sheet.dim_v(p_kreuz, (p_kreuz[0], ground_y), x_353,
                m["kreuzung"], h=H_DIM)

    # --- Waagerechtes Maß Auflagenabstand (320) ------------------------------
    sheet.dim_h(p_hinten, p_vorn, content_top - 9.0,
                m["auflage_abstand"], h=H_DIM)

    # --- Äußere Standflächentiefe unten -------------------------------------
    p_fuss_b_aussen = M(d["fuss_b"][1], 0.0)
    p_fuss_a_aussen = M(d["fuss_a"][0], 0.0)
    sheet.dim_h(p_fuss_b_aussen, p_fuss_a_aussen, ground_y + 5.5,
                m["stand_tiefe"], h=H_DIM)

    # --- Lochabstände entlang der Holme ab Mitte Fußgehrung -----------------
    p_fuss_b_mitte = M(*d["fuss_b_mitte"])
    p_fuss_a_mitte = M(*d["fuss_a_mitte"])
    sheet.dim_aligned(p_fuss_b_mitte, p_kreuz, 10.0,
                      m["loch_abstand_b"], h=H_DIM)
    sheet.dim_aligned(p_fuss_a_mitte, p_kreuz, -10.0,
                      m["loch_abstand_a"], h=H_DIM)

    # --- Hinweise ------------------------------------------------------------
    note_lines = [
        f"Rahmen A (hinten): {m['rahmen_a_b']} × {m['rahmen_a_h']} mm, "
        f"Neigung {m['neigung_a']}° (Säge {m['saege_a']}°), Holm {m['holm_a']} mm, "
        f"Lochabstand {m['loch_abstand_a']} ab Fußmitte",
        f"Rahmen B (vorn): {m['rahmen_b_b']} × {m['rahmen_b_h']} mm, "
        f"Neigung {m['neigung_b']}° (Säge {m['saege_b']}°), Holm {m['holm_b']} mm, "
        f"Lochabstand {m['loch_abstand_b']} ab Fußmitte",
        f"Brettauflage {m['brett_neigung']}° · Öffnung {m['oeffnung']}° · "
        f"Stellmaß {m['stellmass_b']} × {m['stellmass_t']} × {m['stellmass_h']} mm · "
        f"Werkstoff Buche {m['breite']} × {m['staerke']} mm",
        f"Kreuzung: 2 × M8, Loch Ø {m['loch_dm']} mm, {m['spalt']} mm Spalt, "
        f"Kunststoffscheibe {m['scheibe_kunststoff_d']} × {m['scheibe_bohrung']} mm; "
        f"{m['kreuzung_scharf']} mm um die Kreuzung scharf",
    ]
    ny = ground_y + 9.0
    for i, line in enumerate(note_lines):
        sheet.text(8.0, ny + i * 3.2, line, h=2.25, anchor="start")

    # --- Schriftfeld ---------------------------------------------------------
    anzeige = anzeige_name()
    titel = f"Hackbrettständer – {anzeige} – Seitenansicht" if anzeige else "Hackbrettständer – Seitenansicht"
    sheet.title_block(
        150.0 - BORDER - 85.0, 238.0 - BORDER - 24.0, 85.0, 24.0,
        title=titel, number="HBS-03",
        scale="1:5", material=f"Buche {MATERIAL_BREITE:.0f} × {MATERIAL_STAERKE:.0f} mm",
    )

    sheet.save(path)
    print(f"{path.relative_to(ROOT)}: 1:5, DIN 919-1 (DIN EN ISO 128), "
          f"{sheet.width:.0f} × {sheet.height:.0f} mm")


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    render(OUT)


if __name__ == "__main__":
    main()
