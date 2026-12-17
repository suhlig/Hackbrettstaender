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
  KONSTRUKTIONSART
      "auflagen" (Standard): Die Auflagen und SEITENVORGABE legen die
      Seitenansicht fest; Rahmenhöhen, Winkel und Lochabstände werden daraus
      berechnet.
      "rahmen": Rahmenbreiten und die Kettenmaße Fußmitte->Lochmitte
      (LOCH_ABSTAND_VORN/HINTEN) sowie Lochmitte->Oberkante
      (LOCH_ABSTAND_OBEN_VORN/HINTEN) sind vorgegeben. Winkel, Auflagen,
      Auflagenabstand, Lochhöhe, Standtiefe und Zuschnitt folgen daraus.
      Der Öffnungswinkel bleibt variabel (Kette); OEFFNUNG_DARSTELLUNG ist
      nur die im Modell und in den Zeichnungen dargestellte Stellung.
  SEITENVORGABE / STAND_TIEFE / LOCH_HOEHE / LOCH_ABSTAND_VORN / _HINTEN
      Seitenansicht in der Konstruktionsart "auflagen": Äußere
      Standflächentiefe auf dem Boden, Höhe des Bolzenlochs über dem Boden
      und Abstand des Lochs entlang der Holme ab Mitte Fußgehrung. Diese
      vier Maße hängen über die Fußstellung zusammen; SEITENVORGABE
      bestimmt, welches vorgegeben wird. Füße weiter außen (tiefer) ->
      flachere Rahmen, höhere Kreuzung.

Die Auflagen sind die Stellschraube: sie legen die Rahmenneigung und damit
auch die Gelenk-(Bolzen-)Höhe fest.
"""
from __future__ import annotations

import math
import json

from variante import aktive_variante, anzeige_name, dokument_titel, lade_deltas

# --- Kennzahlen -------------------------------------------------------------
KONSTRUKTIONSART = "auflagen"  # "auflagen" oder "rahmen"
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
# Nur Konstruktionsart "rahmen": Lochmitte bis Oberkante entlang der Holmmitte
LOCH_ABSTAND_OBEN_VORN = 0.0
LOCH_ABSTAND_OBEN_HINTEN = 0.0
# Konstruktionsart "rahmen": dargestellter Öffnungswinkel in Grad; in der
# Werkstatt ist die Öffnung variabel und wird über die Kette eingestellt.
OEFFNUNG_DARSTELLUNG = 46.0

MATERIAL_STAERKE = 18.0   # aus 19 mm gehobelt
MATERIAL_BREITE = 40.0    # aus 43 mm gehobelt
ROH_STAERKE = 19.0        # Regalstollen vor dem Hobeln
ROH_BREITE = 43.0
RAHMEN_HINTEN_BREITE = 400.0
RIEGEL_UNTEN_HOEHE = 80.0  # lokale Unterkante der Strebe von Rahmen B über dem Fuß
RIEGEL_LICHT_VORN = 120.0  # lichte Höhe unter der Strebe von Rahmen A (unten vorn) über dem Boden
UEBERDECKUNG_UNTEN = 0.7  # verdeckte Überdeckung der unteren Strebe je Seite
                          # (fertig bleibt die Strebe 404/320; 0,7 statt 0,2, weil
                          # der Domino-Fräser an der verschobenen vorderen Ecke
                          # sonst in eine numerische Degeneration läuft)
KLOTZ = 40.0              # Klötze 40 x 40, eine Materialbreite unter der Traverse
STOCK_LANG = 2500.0
STOLLEN_ANZAHL = 3        # Regalstollen, aus denen der Zuschnitt entsteht
STOLLEN_REST = 2000.0     # bleiben vom letzten Stollen nach dem Zuschnitt (rund 2 m)

# Ecken, Kreuzung und Oberfläche: dieselben Werte für Modell, Zeichnungen
# und Dokumente.
DOMINO_ANZAHL = 8
DOMINO_LAENGE = 40.0      # Domino 6 x 40
DOMINO_DICKE = 6.0
DOMINO_BREITE = 20.0      # Schlitzbreite in der Rahmenebene
DOMINO_EINBIND_TIEFE = 20.0  # je Teil, zusammen 40
DOMINO_SCHLITZ_TIEFE = 20.0
DOMINO_CLEARANCE = 0.1
KREUZUNG_SCHARF = 60.0    # je Holm um die Kreuzung scharf lassen
KANTEN_RADIUS = 3.0       # R3 nach dem Verleimen

# Beschläge an der Kreuzung
BOHRUNG_DURCHMESSER = 8.5
SPALT = 2.0               # Spalt zwischen den Rahmen
BOLZEN_LAENGE = 105.0     # Gewindestange M8, gekürzt
SCHEIBE_KUNSTSTOFF_D = 17.0
SCHEIBE_BOHRUNG = 8.4
SCHEIBE_AUSSEN_D = 25.0
KETTE_GLIED = 3.0
KETTE_LAENGE = 600.0

# Oberfläche: nach dem Hobeln schleifen, einmal mit Holzöl behandeln.
SANDING_GRITS = [180, 240]
OIL_COATS = 1
OIL_MINUTES_PER_M2 = 6.0
OIL_DRYING_HOURS = 24.0
OIL_FINAL_DRYING_HOURS = 24.0


def _variante_anwenden() -> None:
    """Überschreibt Kennzahlen aus ``varianten/<name>.toml`` (Delta zur Standardvariante)."""
    name = aktive_variante()
    if name is None:
        return
    abgeleitet = {
        "RAHMEN_VORN_BREITE": "STAND_BREITE",
    }
    seitenvorgaben = (
        "stand_tiefe",
        "loch_hoehe",
        "loch_abstand_vorn",
        "loch_abstand_hinten",
    )
    deltas = lade_deltas(name)
    konstruktionsarten = ("auflagen", "rahmen")
    modus = deltas.get("KONSTRUKTIONSART", KONSTRUKTIONSART)
    if not isinstance(modus, str) or modus not in konstruktionsarten:
        raise SystemExit(
            f"Variante {name!r}: KONSTRUKTIONSART muss eine von "
            f"{', '.join(konstruktionsarten)} sein"
        )
    if modus == "rahmen":
        verboten = {
            "AUFLAGE_VORN", "AUFLAGE_HINTEN", "AUFLAGE_ABSTAND",
            "SEITENVORGABE", "STAND_TIEFE", "LOCH_HOEHE",
        }
    else:
        verboten = {"LOCH_ABSTAND_OBEN_VORN", "LOCH_ABSTAND_OBEN_HINTEN"}
    for key, wert in deltas.items():
        if key in abgeleitet:
            raise SystemExit(
                f"Variante {name!r}: {key} ist abgeleitet; setze {abgeleitet[key]} stattdessen"
            )
        if key in verboten:
            raise SystemExit(
                f"Variante {name!r}: {key} gilt nicht in Konstruktionsart {modus!r}"
            )
        if key not in globals() or not key.isupper():
            raise SystemExit(f"Variante {name!r}: unbekannte Kennzahl {key!r}")
        standard = globals()[key]
        if isinstance(standard, bool):
            if not isinstance(wert, bool):
                raise SystemExit(f"Variante {name!r}: {key} muss true oder false sein")
        elif isinstance(standard, (int, float)):
            if isinstance(wert, bool) or not isinstance(wert, (int, float)):
                raise SystemExit(f"Variante {name!r}: {key} muss eine Zahl sein")
            if wert <= 0:
                raise SystemExit(f"Variante {name!r}: {key} muss positiv sein")
            if isinstance(standard, int):
                if isinstance(wert, float) and not wert.is_integer():
                    raise SystemExit(f"Variante {name!r}: {key} muss ganzzahlig sein")
                wert = int(wert)
            else:
                wert = float(wert)
        elif isinstance(standard, str):
            if not isinstance(wert, str):
                raise SystemExit(f"Variante {name!r}: {key} muss Text sein")
            if key == "SEITENVORGABE" and wert not in seitenvorgaben:
                raise SystemExit(
                    f"Variante {name!r}: SEITENVORGABE muss eine von "
                    f"{', '.join(seitenvorgaben)} sein"
                )
            if key == "KONSTRUKTIONSART" and wert not in konstruktionsarten:
                raise SystemExit(
                    f"Variante {name!r}: KONSTRUKTIONSART muss eine von "
                    f"{', '.join(konstruktionsarten)} sein"
                )
        elif isinstance(standard, list):
            if (
                not isinstance(wert, list)
                or not all(
                    isinstance(item, int) and not isinstance(item, bool) and item > 0
                    for item in wert
                )
            ):
                raise SystemExit(
                    f"Variante {name!r}: {key} muss eine Liste positiver Ganzzahlen sein"
                )
        else:
            raise SystemExit(f"Variante {name!r}: {key} lässt sich nicht überschreiben")
        globals()[key] = wert


_variante_anwenden()
if KONSTRUKTIONSART == "rahmen":
    for _key in (
        "LOCH_ABSTAND_VORN", "LOCH_ABSTAND_HINTEN",
        "LOCH_ABSTAND_OBEN_VORN", "LOCH_ABSTAND_OBEN_HINTEN",
    ):
        if globals()[_key] <= 0:
            raise SystemExit(
                f"Konstruktionsart 'rahmen': {_key} muss positiv gesetzt sein"
            )
    if not 0 < OEFFNUNG_DARSTELLUNG < 180:
        raise SystemExit("Konstruktionsart 'rahmen': OEFFNUNG_DARSTELLUNG muss zwischen 0 und 180 liegen")

RAHMEN_VORN_BREITE = STAND_BREITE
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


def _seitenriss_aus_rahmen(
    th_f: float, H_f: float, ty_f: float, tz_f: float,
    th_r: float, H_r: float, ty_r: float, tz_r: float,
    e: float = 0.0,
) -> dict[str, float]:
    """Seitenansicht aus den fertigen Rahmenlagen (gemeinsam für beide Arten)."""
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


def seitenriss_auflagen(e: float) -> dict[str, float]:
    """Komplette Seitenansicht für den symmetrischen Fußversatz e.

    Konstruktionsart "auflagen": Die Auflagepunkte und der Auflagenabstand
    sind vorgegeben; Rahmenwinkel, Rahmenhöhen und Lochabstände folgen.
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

    return _seitenriss_aus_rahmen(
        th_f, H_f, ty_f, tz_f, th_r, H_r, ty_r, tz_r, e
    )


def seitenriss_rahmen(oeffnung_deg: float) -> dict[str, float]:
    """Seitenansicht für die Konstruktionsart "rahmen".

    Rahmenbreiten und Kettenmaße (Fußmitte -> Lochmitte -> Oberkante) sind
    vorgegeben. Die Rahmen sind damit starr; die Öffnung bleibt ein freier
    Parameter (Kette). Für den dargestellten Öffnungswinkel werden beide
    Rahmen so gedreht, dass ihre Füße auf dem Boden stehen und die Lochmitten
    zur Deckung kommen; alle Auflagen- und Stellmaße folgen.
    """
    s_a = LOCH_ABSTAND_HINTEN
    s_b = LOCH_ABSTAND_VORN
    t_a = LOCH_ABSTAND_OBEN_HINTEN
    t_b = LOCH_ABSTAND_OBEN_VORN
    ziel = math.radians(oeffnung_deg)

    def summe(h: float) -> float:
        ca = min(1.0, max(-1.0, h / s_a))
        cb = min(1.0, max(-1.0, h / s_b))
        return math.acos(ca) + math.acos(cb)

    lo = 1e-7
    hi = min(s_a, s_b) * (1.0 - 1e-12)
    if not (summe(lo) > ziel > summe(hi)):
        raise SystemExit(
            f"Öffnungswinkel {oeffnung_deg:g}° ist mit den Kettenmaßen nicht erreichbar "
            f"(möglich: {math.degrees(summe(hi)):.1f}° bis {math.degrees(summe(lo)):.1f}°)"
        )
    for _ in range(80):
        mid = (lo + hi) / 2
        if summe(mid) > ziel:
            lo = mid
        else:
            hi = mid
    h = (lo + hi) / 2
    alpha = math.acos(min(1.0, h / s_a))
    beta = math.acos(min(1.0, h / s_b))

    # Rahmen A (hinten) neigt sich nach vorn (th_r negativ), Rahmen B (vorn)
    # nach hinten (th_f positiv); dieselbe Vorzeichenkonvention wie bisher.
    th_r = -alpha
    th_f = beta
    zl_a = (bt / 2) * abs(math.tan(th_r))
    zl_b = (bt / 2) * abs(math.tan(th_f))
    tz_r = -(bt / 2) * abs(math.sin(th_r))
    tz_f = -(bt / 2) * abs(math.sin(th_f))
    fuss_a_y = -s_a * math.sin(alpha)
    fuss_b_y = s_b * math.sin(beta)
    ty_r = fuss_a_y + zl_a * math.sin(th_r)
    ty_f = fuss_b_y + zl_b * math.sin(th_f)
    H_r = zl_a + s_a + t_a
    H_f = zl_b + s_b + t_b
    return _seitenriss_aus_rahmen(
        th_f, H_f, ty_f, tz_f, th_r, H_r, ty_r, tz_r, 0.0
    )


def seitenriss(e: float | None = None) -> dict[str, float]:
    """Seitenansicht der aktiven Konstruktionsart."""
    if KONSTRUKTIONSART == "rahmen":
        return seitenriss_rahmen(OEFFNUNG_DARSTELLUNG)
    if e is None:
        e = fussversatz()
    return seitenriss_auflagen(e)


def fussversatz() -> float:
    """Fußversatz E, der zur gewählten SEITENVORGABE passt."""
    if KONSTRUKTIONSART != "auflagen":
        raise SystemExit("Fußversatz gibt es nur in Konstruktionsart 'auflagen'")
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
        return messwert(seitenriss_auflagen(e)) - ziel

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


def vordere_riegel_hoehe(riss: dict[str, float] | None = None) -> float:
    """Lokale Unterkante der Strebe von Rahmen A (unten vorn) für RIEGEL_LICHT_VORN."""
    if riss is None:
        riss = seitenriss()
    return riegel_licht_z(riss["th_r"], riss["tz_r"], RIEGEL_LICHT_VORN)


def zahl(wert: float, stellen: int = 0) -> str:
    """Zahl in deutscher Schreibweise (Komma, ohne überflüssige Nullen)."""
    text = f"{wert:.{stellen}f}"
    if stellen > 0:
        text = text.rstrip("0").rstrip(".")
    return text.replace(".", ",")


def _gedreht(ty: float, tz: float, th: float, yl: float, zl: float) -> tuple[float, float]:
    """Lokale Rahmenkoordinaten (y quer zur Rahmenebene, z längs) nach (y, z)."""
    c, s = math.cos(th), math.sin(th)
    return ty + yl * c - zl * s, tz + yl * s + zl * c


def rahmen_daten() -> list[dict]:
    """Die beiden Rahmen mit allen Maßen und der Lage im Seitenriss.

    Grundlage für Zeichnungen (DIN), Etiketten und Stückliste. A ist der
    hintere, schmale Rahmen, B der vordere, breite mit den Klötzen.
    """
    riss = seitenriss()
    cz = riss["kreuzung_z"]
    daten = []
    for key, titel, breite, klotz, th_key, H_key, ty_key, tz_key, riegel_uk in [
        ("A", "Rahmen A (hinten)", RAHMEN_HINTEN_BREITE, False,
         "th_r", "H_r", "ty_r", "tz_r", vordere_riegel_hoehe(riss)),
        ("B", "Rahmen B (vorn)", RAHMEN_VORN_BREITE, True,
         "th_f", "H_f", "ty_f", "tz_f", RIEGEL_UNTEN_HOEHE),
    ]:
        th = riss[th_key]
        H = riss[H_key]
        ty = riss[ty_key]
        tz = riss[tz_key]
        winkel = abs(math.degrees(th))
        daten.append({
            "key": key,
            "titel": titel,
            "breite": breite,
            "breite_rund": int(round(breite)),
            "hoehe": H,
            "hoehe_rund": int(round(H)),
            "holm_laenge": H - bw,
            "holm_laenge_rund": int(round(H - bw)),
            "riegel_laenge": breite - 2 * bw,
            "riegel_laenge_rund": int(round(breite - 2 * bw)),
            "riegel_uk": riegel_uk,
            "riegel_uk_rund": int(round(riegel_uk)),
            "klotz": klotz,
            "theta": th,
            "winkel_deg": winkel,
            "saegeblatt_deg": int(round(winkel)),
            "ty": ty,
            "tz": tz,
            "kreuzung_lokal": (cz - tz) / math.cos(th),
        })
    return daten


def seitenansicht_daten() -> dict:
    """Fertige Seitenansicht (mit waagerechtem Fußschnitt) aus den Kennzahlen.

    Koordinaten sind (y, z) in Modell-MM, z nach oben. Die Zeichnungen spiegeln
    y für die Ansicht von links selbst. Die Rahmenpolygone sind die fertigen
    Umrisse mit waagerechter Fußfläche bei z = 0.
    """
    riss = seitenriss()
    cz = riss["kreuzung_z"]

    def poly(th, H, ty, tz):
        fmin, fmax = _fuss_intervall(ty, tz, th)
        tp = _gedreht(ty, tz, th, bt / 2, H)
        tm = _gedreht(ty, tz, th, -bt / 2, H)
        return [(fmin, 0.0), (fmax, 0.0), tp, tm]

    def rechteck(th, H, ty, tz, yl0, yl1, zl0, zl1):
        return [
            _gedreht(ty, tz, th, yl0, zl0),
            _gedreht(ty, tz, th, yl1, zl0),
            _gedreht(ty, tz, th, yl1, zl1),
            _gedreht(ty, tz, th, yl0, zl1),
        ]

    daten_a, daten_b = rahmen_daten()
    th_a, th_b = riss["th_r"], riss["th_f"]
    H_a, H_b = riss["H_r"], riss["H_f"]
    ty_a, tz_a = riss["ty_r"], riss["tz_r"]
    ty_b, tz_b = riss["ty_f"], riss["tz_f"]

    poly_a = poly(th_a, H_a, ty_a, tz_a)
    poly_b = poly(th_b, H_b, ty_b, tz_b)
    klotz = rechteck(th_b, H_b, ty_b, tz_b,
                     bt / 2, bt / 2 + KLOTZ, H_b - 2 * bw, H_b - bw)
    # Untere Streben, in der Seitenansicht durch die Holme verdeckt.
    riegel_a = rechteck(th_a, H_a, ty_a, tz_a,
                        -bt / 2, bt / 2, daten_a["riegel_uk"],
                        daten_a["riegel_uk"] + bw)
    riegel_b = rechteck(th_b, H_b, ty_b, tz_b,
                        -bt / 2, bt / 2, daten_b["riegel_uk"],
                        daten_b["riegel_uk"] + bw)

    alle = poly_a + poly_b + klotz
    ys = [p[0] for p in alle]
    zs = [p[1] for p in alle]
    fuss_b = _fuss_intervall(ty_b, tz_b, th_b)
    fuss_a = _fuss_intervall(ty_a, tz_a, th_a)
    w_a = abs(math.degrees(th_a))
    w_b = abs(math.degrees(th_b))
    brett_neigung = math.degrees(math.atan2(
        riss["z_hinten"] - riss["z_auflage"],
        riss["y_hinten"] - riss["y_auflage"],
    ))
    return {
        "riss": riss,
        "rahmen": {"A": daten_a, "B": daten_b},
        "poly_a": poly_a,
        "poly_b": poly_b,
        "klotz": klotz,
        "riegel_a": riegel_a,
        "riegel_b": riegel_b,
        "auflage_hinten": (riss["y_hinten"], riss["z_hinten"]),
        "auflage_vorn": (riss["y_auflage"], riss["z_auflage"]),
        "kreuzung": (0.0, cz),
        "fuss_a": fuss_a,
        "fuss_b": fuss_b,
        "fuss_a_mitte": ((fuss_a[0] + fuss_a[1]) / 2, 0.0),
        "fuss_b_mitte": ((fuss_b[0] + fuss_b[1]) / 2, 0.0),
        "stand_tiefe": riss["stand_tiefe"],
        "loch_hoehe": cz,
        "loch_abstand_vorn": riss["loch_abstand_vorn"],
        "loch_abstand_hinten": riss["loch_abstand_hinten"],
        "stellen_y_min": min(ys),
        "stellen_y_max": max(ys),
        "stellen_z_max": max(zs),
        "stellmass_tiefe": max(ys) - min(ys),
        "stellmass_hoehe": max(zs),
        "stellmass_breite": RAHMEN_VORN_BREITE,
        "winkel_a": w_a,
        "winkel_b": w_b,
        "saege_a": int(round(w_a)),
        "saege_b": int(round(w_b)),
        "oeffnung": w_b + w_a,
        "brett_neigung": brett_neigung,
    }


def massdaten() -> dict[str, str]:
    """Alle angezeigten Maße als fertige Zeichenketten (deutsche Kommas).

    Typst-Dokumente und Zeichnungen holen ihre Maßzahlen hierher, damit
    dieselbe Kennzahl überall gleich gerundet erscheint.
    """
    riss = seitenriss()
    ans = seitenansicht_daten()
    a, b = ans["rahmen"]["A"], ans["rahmen"]["B"]
    zugabe_a = bt * math.tan(math.radians(ans["winkel_a"]))
    zugabe_b = bt * math.tan(math.radians(ans["winkel_b"]))
    holm_a = a["holm_laenge_rund"]
    holm_b = b["holm_laenge_rund"]
    fehler = [
        bw * math.tan(abs(math.radians(f["winkel_deg"] - f["saegeblatt_deg"])))
        for f in (a, b)
    ]
    daten = {
        "variante": anzeige_name(),
        "variante_titel": dokument_titel(),
        "stellmass_b": zahl(ans["stellmass_breite"]),
        "stellmass_t": zahl(ans["stellmass_tiefe"]),
        "stellmass_h": zahl(ans["stellmass_hoehe"]),
        "rahmen_a_b": zahl(a["breite"]),
        "rahmen_a_h": zahl(a["hoehe"]),
        "rahmen_b_b": zahl(b["breite"]),
        "rahmen_b_h": zahl(b["hoehe"]),
        "breite": zahl(bw),
        "staerke": zahl(bt),
        "rohbreite": zahl(ROH_BREITE),
        "rohstaerke": zahl(ROH_STAERKE),
        "stock_lang": zahl(STOCK_LANG),
        "stollen_anzahl": zahl(STOLLEN_ANZAHL),
        "stollen_rest": zahl(STOLLEN_REST),
        "stollen_rest_m": zahl(STOLLEN_REST / 1000.0),
        "auflage_vorn": zahl(riss["z_auflage"]),
        "auflage_hinten": zahl(riss["z_hinten"]),
        "auflage_abstand": zahl(riss["y_hinten"] - riss["y_auflage"]),
        "kreuzung": zahl(riss["kreuzung_z"]),
        "loch_hoehe": zahl(riss["loch_hoehe"]),
        "loch_abstand_a": zahl(riss["loch_abstand_hinten"]),
        "loch_abstand_b": zahl(riss["loch_abstand_vorn"]),
        "loch_dm": zahl(BOHRUNG_DURCHMESSER, 1),
        "spalt": zahl(SPALT),
        "bohrlaenge": zahl(2 * bw + SPALT),
        "bolzen_len": zahl(BOLZEN_LAENGE),
        "scheibe_kunststoff_d": zahl(SCHEIBE_KUNSTSTOFF_D),
        "scheibe_aussen_d": zahl(SCHEIBE_AUSSEN_D),
        "scheibe_bohrung": zahl(SCHEIBE_BOHRUNG, 1),
        "neigung_a": zahl(ans["winkel_a"], 1),
        "neigung_b": zahl(ans["winkel_b"], 1),
        "saege_a": zahl(ans["saege_a"]),
        "saege_b": zahl(ans["saege_b"]),
        "oeffnung": zahl(ans["oeffnung"]),
        "brett_neigung": zahl(ans["brett_neigung"], 1),
        "holm_a": zahl(holm_a),
        "holm_b": zahl(holm_b),
        "holm_a_roh": zahl(holm_a + zugabe_a),
        "holm_b_roh": zahl(holm_b + zugabe_b),
        "gehrung_zugabe_a": zahl(zugabe_a),
        "gehrung_zugabe_b": zahl(zugabe_b),
        "riegel_a_len": zahl(a["riegel_laenge"]),
        "riegel_b_len": zahl(b["riegel_laenge"]),
        "riegel_a_uk": zahl(a["riegel_uk"]),
        "riegel_b_uk": zahl(b["riegel_uk"]),
        "riegel_a_licht": zahl(RIEGEL_LICHT_VORN),
        "riegel_a_domino": zahl(a["riegel_uk"] + DOMINO_EINBIND_TIEFE),
        "riegel_b_domino": zahl(b["riegel_uk"] + DOMINO_EINBIND_TIEFE),
        "stand_tiefe": zahl(ans["stand_tiefe"], 1),
        "stand_tiefe_rund": zahl(ans["stand_tiefe"]),
        "stand_breite": zahl(STAND_BREITE),
        "diagonal_a": zahl(math.hypot(a["breite"], a["hoehe"])),
        "diagonal_b": zahl(math.hypot(b["breite"], b["hoehe"])),
        "klotz": zahl(KLOTZ),
        "kreuzung_scharf": zahl(KREUZUNG_SCHARF),
        "kreuzung_halb": zahl(KREUZUNG_SCHARF / 2),
        "kanten_radius": zahl(KANTEN_RADIUS),
        "kanten_flach_18": zahl(bt - 2 * KANTEN_RADIUS),
        "kanten_flach_40": zahl(bw - 2 * KANTEN_RADIUS),
        "kanten_abtrag": zahl(2 * KANTEN_RADIUS),
        "scheibe_luft": zahl((bt - SCHEIBE_KUNSTSTOFF_D) / 2, 1),
        "saege_fehler": zahl(math.ceil(max(fehler) * 10) / 10, 1),
        "halb_staerke": zahl(bt / 2),
        "domino_anzahl": zahl(DOMINO_ANZAHL),
        "domino_len": zahl(DOMINO_LAENGE),
        "domino_dicke": zahl(DOMINO_DICKE),
        "domino_breite": zahl(DOMINO_BREITE),
        "domino_breite_halb": zahl(DOMINO_BREITE / 2),
        "domino_einbind": zahl(DOMINO_EINBIND_TIEFE),
        "domino_tiefe": zahl(DOMINO_SCHLITZ_TIEFE),
        "fuss_breite": zahl(bw),
        "fuss_tiefe": zahl(bt / math.cos(b["theta"])),
        "paket_dicke": zahl(2 * bt + SPALT),
        "kreuzung_lokal_a": zahl(a["kreuzung_lokal"]),
        "kreuzung_lokal_b": zahl(b["kreuzung_lokal"]),
        "kette_glied": zahl(KETTE_GLIED),
        "kette_len": zahl(KETTE_LAENGE),
        "kanten_r_text": f"R{zahl(KANTEN_RADIUS)}",
        "fuss_aussen_links": zahl(ans["fuss_b"][1]),
        "fuss_aussen_rechts": zahl(-ans["fuss_a"][0]),
        "fuss_mitte_b": zahl(ans["fuss_b_mitte"][0]),
        "fuss_mitte_a": zahl(-ans["fuss_a_mitte"][0]),
        "fussmitten_abstand": zahl(ans["fuss_b_mitte"][0] - ans["fuss_a_mitte"][0]),
    }
    return daten


def main() -> None:
    riss = seitenriss()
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

    m = massdaten()
    add("create_stock_material",
        name=f"Buche Leimholz Regalstollen {m['stock_lang']} x {m['rohbreite']} x {m['rohstaerke']} (gehobelt {bw:.0f} x {bt:.0f})",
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
    board("A Riegel unten", -(hw - bw + UEBERDECKUNG_UNTEN), -bt / 2, vordere_riegel_hoehe(riss),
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
        text=f"Kanten nach dem Verleimen {m['kanten_r_text']} gerundet; {m['kreuzung_scharf']} mm um die Kreuzung und die Gehrungsflächen der Füße scharf")
    add("add_text", point_mm=[0, y_vorn, 0], offset_mm=[0, -280, -100],
        text=f"Alles {bw:.0f} x {bt:.0f} mm (aus {m['rohbreite']} x {m['rohstaerke']} gehobelt)")
    add("add_text", point_mm=[0, y_vorn, 0], offset_mm=[0, -280, -200],
        text=f"{m['domino_anzahl']} x Domino {m['domino_dicke']} x {m['domino_len']}, mittig, {m['domino_einbind']} mm je Seite")
    add("add_text", point_mm=[0, 0, cz], offset_mm=[0, -360, -150],
        text=f"Kreuzung bei {m['kreuzung']} mm, 2 x M8 verschraubt, Kette begrenzt die Öffnung")
    add("add_text", point_mm=[0, y_auflage, z_auflage], offset_mm=[0, -280, 90],
        text=f"Klötze {KLOTZ:.0f} x {KLOTZ:.0f} hinten am Holm, Oberkante "
             f"{z_auflage:.0f} mm")
    add("paint", ids=["$8.created[0]", "$13.created[0]"], rgb=[208, 168, 150])
    add("check_model")

    for call in calls:
        print(json.dumps(call, ensure_ascii=False))


if __name__ == "__main__":
    main()
