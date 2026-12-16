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
  STAND_BREITE
      Äußere Breite der Standfläche auf dem Boden; zugleich die
      Außenbreite von Rahmen B. Rahmen A bleibt schmaler, damit er beim
      Klappen in B hineinpasst.
  SEITENVORGABE / STAND_TIEFE / LOCH_HOEHE / LOCH_ABSTAND_VORN / _HINTEN
      Seitenansicht: Äußere Standflächentiefe auf dem Boden, Höhe des
      Bolzenlochs über dem Boden und Abstand des Lochs entlang der Holme
      ab Mitte Fußgehrung. Diese vier Maße hängen über die Fußstellung
      zusammen; SEITENVORGABE bestimmt, welches vorgegeben wird.
      Füße weiter außen (tiefer) -> flachere Rahmen, höhere Kreuzung.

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

# Standfläche auf dem Boden: Breite = Außenbreite Rahmen B, Tiefe = äußere
# Fußspannweite. Die Tiefe ist mit der Bolzenlage gekoppelt (siehe unten).
STAND_BREITE = 484.0

# Seitenansicht: genau eine Vorgabe wählen; die übrigen drei Maße folgen.
#   "stand_tiefe"          STAND_TIEFE (äußere Fußspannweite auf dem Boden)
#   "loch_hoehe"           LOCH_HOEHE (Bolzenloch waagerecht über dem Boden)
#   "loch_abstand_vorn"    LOCH_ABSTAND_VORN (Rahmen B, ab Mitte Fußgehrung)
#   "loch_abstand_hinten"  LOCH_ABSTAND_HINTEN (Rahmen A, ab Mitte Fußgehrung)
SEITENVORGABE = "stand_tiefe"
STAND_TIEFE = 319.82      # entspricht dem bisherigen Fußversatz 0
LOCH_HOEHE = 352.95
LOCH_ABSTAND_VORN = 387.14
LOCH_ABSTAND_HINTEN = 380.14

MATERIAL_STAERKE = 18.0   # aus 19 mm gehobelt
MATERIAL_BREITE = 40.0    # aus 43 mm gehobelt
RAHMEN_VORN_BREITE = STAND_BREITE
RAHMEN_HINTEN_BREITE = 400.0
RIEGEL_UNTEN_HOEHE = 80.0  # lokale Unterkante der Strebe von Rahmen B über dem Fuß
RIEGEL_LICHT_VORN = 120.0  # lichte Höhe unter der Strebe von Rahmen A (unten vorn) über dem Boden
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


def _fuss_intervall(ty: float, tz: float, th: float) -> tuple[float, float]:
    """Schnitt der Holmflanken mit dem Boden (z = 0) im Seitenriss."""
    center = ty + tz * math.tan(th)
    half = (bt / 2) / math.cos(th)
    return center - half, center + half


def seitenriss(e: float) -> dict[str, float]:
    """Komplette Seitenansicht für den symmetrischen Fußversatz e.

    Liefert Winkel, Rahmenhöhen und Verschiebungen, die Auflagepunkte, die
    äußere Standflächentiefe und die Bolzenlage (über dem Boden und entlang
    beider Holme ab Mitte Fußgehrung).
    """
    D = AUFLAGE_ABSTAND
    # Vorderer Rahmen trägt die vordere Auflage (Klotz), sein Fuß steht hinten;
    # hinterer Rahmen trägt die Auflage bei x = D, sein Fuß steht vorn.
    th_f, H_f, ty_f, tz_f = rahmen_kennzahlen(0.0, AUFLAGE_VORN, D + e, KLOTZ)
    th_r, H_r, ty_r, tz_r = rahmen_kennzahlen(D, AUFLAGE_HINTEN, -e, 0.0)

    # Der Klotz sitzt eine halbe Brettdicke hinter der Rahmenmitte (Oberkante
    # bei lokalem y = +bt). Damit die Auflage trotzdem auf dem Sollmaß bleibt,
    # wird der vordere Rahmen um (bt*cos, bt*sin) zurückgesetzt (Option 2).
    ty_f -= bt * math.cos(th_f)
    tz_f -= bt * math.sin(th_f)

    uf = (-math.sin(th_f), math.cos(th_f))
    ur = (-math.sin(th_r), math.cos(th_r))
    cx, cz = schnittpunkt((ty_f, tz_f), uf, (ty_r, tz_r), ur)
    shift = -cx  # Kreuzung auf Y = 0 legen
    ty_f += shift
    ty_r += shift

    # tatsächliche Auflagepunkte (Klotz-Oberkante Mitte / hintere Oberkante)
    y_auflage = ty_f + bt * math.cos(th_f) - (H_f - bw) * math.sin(th_f)
    z_auflage = tz_f + bt * math.sin(th_f) + (H_f - bw) * math.cos(th_f)
    y_hinten = ty_r - H_r * math.sin(th_r)
    z_hinten = tz_r + H_r * math.cos(th_r)

    fuss_vorn = _fuss_intervall(ty_f, tz_f, th_f)
    fuss_hinten = _fuss_intervall(ty_r, tz_r, th_r)
    stand_tiefe = (
        max(fuss_vorn[1], fuss_hinten[1])
        - min(fuss_vorn[0], fuss_hinten[0])
    )

    return {
        "e": e,
        "th_f": th_f, "H_f": H_f, "ty_f": ty_f, "tz_f": tz_f,
        "th_r": th_r, "H_r": H_r, "ty_r": ty_r, "tz_r": tz_r,
        "y_auflage": y_auflage, "z_auflage": z_auflage,
        "y_hinten": y_hinten, "z_hinten": z_hinten,
        "kreuzung_z": cz,
        "stand_tiefe": stand_tiefe,
        "loch_hoehe": cz,
        "loch_abstand_vorn": cz / math.cos(th_f),
        "loch_abstand_hinten": cz / math.cos(th_r),
    }


def fussversatz() -> float:
    """Fußversatz E, der zur gewählten SEITENVORGABE passt."""
    messungen = {
        "stand_tiefe": lambda r: r["stand_tiefe"],
        "loch_hoehe": lambda r: r["loch_hoehe"],
        "loch_abstand_vorn": lambda r: r["loch_abstand_vorn"],
        "loch_abstand_hinten": lambda r: r["loch_abstand_hinten"],
    }
    ziele = {
        "stand_tiefe": STAND_TIEFE,
        "loch_hoehe": LOCH_HOEHE,
        "loch_abstand_vorn": LOCH_ABSTAND_VORN,
        "loch_abstand_hinten": LOCH_ABSTAND_HINTEN,
    }
    if SEITENVORGABE not in messungen:
        raise ValueError(f"Unbekannte SEITENVORGABE: {SEITENVORGABE!r}")
    messwert = messungen[SEITENVORGABE]
    ziel = ziele[SEITENVORGABE]

    def f(e: float) -> float:
        return messwert(seitenriss(e)) - ziel

    if abs(f(0.0)) < 0.005:
        return 0.0

    # Alle vier Maße wachsen monoton mit E.
    if f(0.0) < 0.0:
        lo, hi = 0.0, 10.0
        for _ in range(60):
            if f(hi) >= 0.0:
                break
            lo, hi = hi, hi * 2 + 10.0
        else:
            raise ValueError("SEITENVORGABE nicht erreichbar (zu groß)")
    else:
        lo, hi = -10.0, 0.0
        for _ in range(60):
            if f(lo) <= 0.0:
                break
            lo, hi = lo * 2 - 10.0, lo
        else:
            raise ValueError("SEITENVORGABE nicht erreichbar (zu klein)")

    for _ in range(80):
        mid = (lo + hi) / 2
        if f(mid) < 0.0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def riegel_licht_z(th: float, tz: float, licht: float) -> float:
    """Lokale Unterkante einer Strebe, die im um `th` gedrehten Rahmen
    `licht` mm über dem Boden liegt.

    Die tiefste Kante liegt je nach Neigung vorn oder hinten:
    z_welt = tz + min(y * sin(th)) + z_lokal * cos(th), y = ±bt/2.
    """
    return (licht - tz + (bt / 2) * abs(math.sin(th))) / math.cos(th)


def vordere_riegel_hoehe(e: float | None = None) -> float:
    """Lokale Unterkante der Strebe von Rahmen A (unten vorn) für RIEGEL_LICHT_VORN."""
    if e is None:
        e = fussversatz()
    th_r, _, _, tz_r = rahmen_kennzahlen(
        AUFLAGE_ABSTAND, AUFLAGE_HINTEN, -e, 0.0)
    return riegel_licht_z(th_r, tz_r, RIEGEL_LICHT_VORN)


def main() -> None:
    e = fussversatz()
    riss = seitenriss(e)
    th_f, H_f, ty_f, tz_f = (
        riss["th_f"], riss["H_f"], riss["ty_f"], riss["tz_f"])
    th_r, H_r, ty_r, tz_r = (
        riss["th_r"], riss["H_r"], riss["ty_r"], riss["tz_r"])
    y_auflage = riss["y_auflage"]
    z_auflage = riss["z_auflage"]
    y_hinten = riss["y_hinten"]
    z_hinten = riss["z_hinten"]
    cz = riss["kreuzung_z"]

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
          RIEGEL_UNTEN_HOEHE,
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
    board("A Riegel unten", -(hw - bw + UEBERDECKUNG_UNTEN), -bt / 2, vordere_riegel_hoehe(e),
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
        text="Kanten nach dem Verleimen R3 gerundet; 60 mm um die Kreuzung und die Gehrungsflächen der Füße scharf")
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
