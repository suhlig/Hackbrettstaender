#!/usr/bin/env python3
"""Erzeugt das Build-Rezept (`build.bup.jsonl`) für den Hackbrettständer.

BenchUp selbst hat keine Parametrik (keine Variablen/Zwangsbedingungen); die
Rotation ist eine feste Transformation in der Projektdatei. Darum rechnet
dieses Skript die gesamte Geometrie aus wenigen Kennzahlen und schreibt das
Rezept, aus dem die `.bup` neu gebaut wird:

    python3 tools/build_model.py > build.bup.jsonl
    benchup new hackbrettstaender.bup --force --name "Hackbrettständer"
    benchup call hackbrettstaender.bup --batch build.bup.jsonl --brief
    python3 tools/add_dominoes.py hackbrettstaender.bup

Kennzahlen (alles mm):

  AUFLAGE_VORN / AUFLAGE_HINTEN
      Höhe der Instrumentenauflage über dem Boden: vorn auf den Klötzen,
      hinten auf der Oberkante des hinteren Rahmens.
  AUFLAGE_ABSTAND
      Waagerechter Abstand zwischen vorderer und hinterer Auflage.
  FUSS_UEBERSTAND
      Wie weit die Füße je Seite ÜBER die Auflagen hinausstehen.
      0  -> Füße senkrecht unter den Auflagen; die Rahmen sind die
            Diagonalen des Rechtecks (Kreuzung fast in Stilmitte, ~376 mm).
      >0 -> Füße weiter außen: flacherer Winkel, breitere/kippsicherere
            Standfläche, Kreuzung wandert nach oben.

Die Auflagen sind die Stellschraube: sie legen die Rahmenneigung und damit
auch die Gelenk-(Bolzen-)Höhe fest.
"""
from __future__ import annotations

import math
import json

# --- Kennzahlen -------------------------------------------------------------
AUFLAGE_VORN = 710.0      # Klotz-Oberkante
AUFLAGE_HINTEN = 800.0    # Oberkante hinterer Rahmen
AUFLAGE_ABSTAND = 320.0   # waagerecht
FUSS_UEBERSTAND = 0.0     # 0 = Füße unter den Auflagen (Option B)

MATERIAL_STAERKE = 18.0   # aus 19 mm gehobelt
MATERIAL_BREITE = 40.0    # aus 43 mm gehobelt
RAHMEN_VORN_BREITE = 484.0
RAHMEN_HINTEN_BREITE = 400.0
RIEGEL_UNTEN_HOEHE = 80.0  # lokale Unterkante der hinteren Strebe über dem Fuß
RIEGEL_LICHT_VORN = 120.0  # lichte Höhe unter der vorderen Strebe über dem Boden
UEBERDECKUNG_UNTEN = 0.7  # verdeckte Überdeckung der unteren Strebe je Seite
                          # (fertig bleibt die Strebe 404/320; 0,7 statt 0,2, weil
                          # der Domino-Fräser an der verschobenen vorderen Ecke
                          # sonst in eine numerische Degeneration läuft)
KLOTZ = 40.0              # Klötze 40 x 40, eine Materialbreite unter der Traverse
STOCK_LANG = 2500.0

# Oberfläche: nach dem Hobeln schleifen, einmal mit Holzöl behandeln.
SANDING_GRITS = [120, 180, 240]
OIL_COATS = 1
OIL_MINUTES_PER_M2 = 6.0
OIL_DRYING_HOURS = 24.0
OIL_FINAL_DRYING_HOURS = 24.0

bt = MATERIAL_STAERKE
bw = MATERIAL_BREITE


def rahmen_kennzahlen(cx, cz, fuss_x, offset):
    """Rahmen als Gerade von (fuss_x, 0) zur Auflage (cx, cz) im Seitenriss.

    offset: wie weit die Auflage unter der Oberkante der oberen Traverse liegt
            (vorn: eine Materialbreite für den Klotz, hinten: 0).
    Rückgabe: Drehwinkel theta, Rahmenhöhe H, Translation (ty, tz) so, dass
    die gebaute, achsparallele Rahmenfläche an der richtigen Stelle landet.
    """
    laenge = math.hypot(cx - fuss_x, cz)
    ux, uz = (cx - fuss_x) / laenge, cz / laenge
    theta = math.atan2(-ux, uz)
    s, c = math.sin(theta), math.cos(theta)
    tz = -(bt / 2) * abs(s)          # höhere Fuß-Ecke liegt auf dem Boden
    hoehe_bis_auflage = (cz - tz) / c
    H = hoehe_bis_auflage + offset
    ty = cx + hoehe_bis_auflage * s
    return theta, H, ty, tz


def schnittpunkt(p, u, q, v):
    det = u[0] * (-v[1]) - u[1] * (-v[0])
    rx, ry = q[0] - p[0], q[1] - p[1]
    t = (rx * (-v[1]) - ry * (-v[0])) / det
    return (p[0] + t * u[0], p[1] + t * u[1])


def riegel_licht_z(th: float, tz: float, licht: float) -> float:
    """Lokale Unterkante einer Strebe, die im um `th` gedrehten Rahmen
    `licht` mm über dem Boden liegt.

    Die tiefste Kante ist die vordere (y = -bt/2):
    z_welt = tz + (-bt/2) * sin(th) + z_lokal * cos(th).
    """
    return (licht - tz + (bt / 2) * math.sin(th)) / math.cos(th)


def vordere_riegel_hoehe() -> float:
    """Lokale Unterkante der vorderen Strebe für RIEGEL_LICHT_VORN im Ständer."""
    th_f, _, _, tz_f = rahmen_kennzahlen(
        0.0, AUFLAGE_VORN, AUFLAGE_ABSTAND + FUSS_UEBERSTAND, KLOTZ)
    tz_f -= bt * math.sin(th_f)
    return riegel_licht_z(th_f, tz_f, RIEGEL_LICHT_VORN)


def main() -> None:
    D = AUFLAGE_ABSTAND
    E = FUSS_UEBERSTAND
    # Vorderer Rahmen trägt die vordere Auflage (Klotz), sein Fuß steht hinten;
    # hinterer Rahmen trägt die Auflage bei x=D, sein Fuß steht vorn.
    th_f, H_f, ty_f, tz_f = rahmen_kennzahlen(0.0, AUFLAGE_VORN, D + E, KLOTZ)
    th_r, H_r, ty_r, tz_r = rahmen_kennzahlen(D, AUFLAGE_HINTEN, -E, 0.0)

    # Der Klotz sitzt eine halbe Brettdicke hinter der Rahmenmitte (Oberkante
    # bei lokalem y = +bt). Damit die Auflage trotzdem auf dem Sollmaß bleibt,
    # wird der vordere Rahmen um (bt*cos, bt*sin) zurückgesetzt (Option 2).
    ty_f -= bt * math.cos(th_f)
    tz_f -= bt * math.sin(th_f)

    uf = (-math.sin(th_f), math.cos(th_f))
    ur = (-math.sin(th_r), math.cos(th_r))
    cx, cz = schnittpunkt((ty_f, tz_f), uf, (ty_r, tz_r), ur)
    shift = -cx  # Kreuzung auf Y=0 legen
    ty_f += shift
    ty_r += shift

    # tatsächliche Auflagepunkte (Klotz-Oberkante Mitte / hintere Oberkante)
    y_auflage = ty_f + bt * math.cos(th_f) - (H_f - bw) * math.sin(th_f)
    z_auflage = tz_f + bt * math.sin(th_f) + (H_f - bw) * math.cos(th_f)
    y_hinten = ty_r - H_r * math.sin(th_r)
    z_hinten = tz_r + H_r * math.cos(th_r)
    y_vorn = y_auflage
    abstand_ist = y_hinten - y_auflage
    neigung = math.degrees(math.atan2(z_hinten - z_auflage, abstand_ist))
    neigung_txt = f"{neigung:.1f}".replace(".", ",")

    calls: list[dict] = []

    def add(tool, **kw):
        calls.append({"tool": tool, "arguments": kw})

    add("create_stock_material",
        name=f"Buche Leimholz Regalstollen 2500 x 43 x 19 (gehobelt {bw:.0f} x {bt:.0f})",
        thickness_mm=bt, width_mm=bw, length_mm=STOCK_LANG)

    def board(name, ox, oy, oz, sx, sy, sz, grain):
        add("create_board", name=name,
            origin_mm=[round(ox, 3), round(oy, 3), round(oz, 3)],
            size_mm=[round(sx, 3), round(sy, 3), round(sz, 3)],
            grain_axis=grain)

    # --- vorderer Rahmen (breit, tiefer) mit zwei Klötzen ---
    W = RAHMEN_VORN_BREITE
    hw = W / 2
    board("B Holm links", -hw, -bt / 2, 0, bw, bt, H_f - bw + 0.2, "z")
    board("B Holm rechts", hw - bw, -bt / 2, 0, bw, bt, H_f - bw + 0.2, "z")
    board("B Traverse oben", -hw, -bt / 2, H_f - bw, W, bt, bw, "x")
    board("B Riegel unten", -(hw - bw + UEBERDECKUNG_UNTEN), -bt / 2,
          riegel_licht_z(th_f, tz_f, RIEGEL_LICHT_VORN),
          W - 2 * bw + 2 * UEBERDECKUNG_UNTEN, bt, bw, "x")
    # Klötze sitzen auf der Innenseite (hinten, +y) direkt hinter den Holmen und
    # unter der oberen Traverse: 40 x 40, eine Materialbreite unter der Oberkante.
    board("B Klotz links", -hw, bt / 2, H_f - 2 * bw, bw, bt, bw, "x")
    board("B Klotz rechts", hw - bw, bt / 2, H_f - 2 * bw, bw, bt, bw, "x")
    add("group", ids=["$2.created", "$3.created", "$4.created", "$5.created",
                      "$6.created", "$7.created"],
        name="Rahmen B vorn (breit, tiefer)", component=False)

    # --- hinterer Rahmen (schmal, höher) ---
    W = RAHMEN_HINTEN_BREITE
    hw = W / 2
    board("A Holm links", -hw, -bt / 2, 0, bw, bt, H_r - bw + 0.2, "z")
    board("A Holm rechts", hw - bw, -bt / 2, 0, bw, bt, H_r - bw + 0.2, "z")
    board("A Traverse oben", -hw, -bt / 2, H_r - bw, W, bt, bw, "x")
    board("A Riegel unten", -(hw - bw + UEBERDECKUNG_UNTEN), -bt / 2, RIEGEL_UNTEN_HOEHE,
          W - 2 * bw + 2 * UEBERDECKUNG_UNTEN, bt, bw, "x")
    add("group", ids=["$9.created", "$10.created", "$11.created", "$12.created"],
        name="Rahmen A hinten (schmal, hoeher)", component=False)

    add("set_material", ids=["$8.created[0]", "$13.created[0]"],
        material_id="$1.material_id")
    add("rotate", ids=["$8.created[0]"], pivot_mm=[0, 0, 0], axis="x",
        degrees=round(math.degrees(th_f), 4))
    add("move", ids=["$8.created[0]"], delta_mm=[0, round(ty_f, 3), round(tz_f, 3)])
    add("rotate", ids=["$13.created[0]"], pivot_mm=[0, 0, 0], axis="x",
        degrees=round(math.degrees(th_r), 4))
    add("move", ids=["$13.created[0]"], delta_mm=[0, round(ty_r, 3), round(tz_r, 3)])

    # --- Bemaßung und Notizen ---
    hw_vorn = RAHMEN_VORN_BREITE / 2
    add("add_dimension", start_mm=[-hw_vorn, 0, 0], end_mm=[hw_vorn, 0, 0],
        offset_mm=[0, 0, -180], axis="x")
    add("add_dimension", start_mm=[0, y_hinten, 0], end_mm=[0, y_hinten, z_hinten],
        offset_mm=[260, 0, 0], axis="z")
    add("add_dimension", start_mm=[0, y_auflage, 0], end_mm=[0, y_auflage, z_auflage],
        offset_mm=[-260, 0, 0], axis="z")
    add("add_dimension", start_mm=[0, y_auflage, z_auflage],
        end_mm=[0, y_hinten, z_hinten], offset_mm=[0, 0, 140], axis="y")

    add("add_text", point_mm=[0, 0, z_hinten], offset_mm=[0, 0, 250],
        text="Hackbrettständer")
    add("add_text", point_mm=[0, 0, z_hinten], offset_mm=[0, 0, 185],
        text=f"Rahmen vorn {RAHMEN_VORN_BREITE:.0f} (breit, tiefer), hinten "
             f"{RAHMEN_HINTEN_BREITE:.0f}, ineinander klappbar")
    add("add_text", point_mm=[0, 0, z_hinten], offset_mm=[0, 0, 120],
        text=f"Auflagen {z_auflage:.0f} und {z_hinten:.0f} mm, "
             f"{abstand_ist:.0f} mm auseinander, Brett {neigung_txt} Grad schräg")
    add("add_text", point_mm=[0, 0, z_hinten], offset_mm=[0, 0, 55],
        text="Kanten nach dem Verleimen R3 gerundet; 12 mm beiderseits der Fugen, 60 mm um die Kreuzung scharf")
    add("add_text", point_mm=[0, y_vorn, 0], offset_mm=[0, -280, -100],
        text=f"Alles {bw:.0f} x {bt:.0f} mm (aus 43 x 19 gehobelt)")
    add("add_text", point_mm=[0, y_vorn, 0], offset_mm=[0, -280, -200],
        text="8 x Domino 6 x 40, mittig, 20 mm je Seite")
    add("add_text", point_mm=[0, 0, cz], offset_mm=[0, -360, -150],
        text=f"Kreuzung bei {cz:.0f} mm, 2 x M8 verschraubt, Kette begrenzt die Öffnung")
    add("add_text", point_mm=[0, y_auflage, z_auflage], offset_mm=[0, -280, 90],
        text="Klötze 40 x 40 hinten am Holm, Oberkante "
             f"{z_auflage:.0f} mm")
    add("paint", ids=["$8.created[0]", "$13.created[0]"], rgb=[208, 168, 150])
    add("check_model")

    for call in calls:
        print(json.dumps(call, ensure_ascii=False))


if __name__ == "__main__":
    main()
