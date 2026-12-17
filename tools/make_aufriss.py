#!/usr/bin/env python3
"""Erzeugt den 1:1-Aufriss (Seitenansicht X-Bock) als A4-Kacheln.

Die Geometrie und alle Maßzahlen kommen aus ``tools/build_model.py``
(Modell-Millimeter; 1 SVG-Millimeter = 1 mm auf dem Papier). Jede Kachel
ist eine A4-Seite mit Überlappung, Kachelnummer, Passkreuzen und einem
200-mm-Kontrollmaß. Zusätzlich entsteht eine Übersichtsseite mit dem
Kachelplan und den Hinweisen.

    python3 tools/make_aufriss.py
    typst compile docs/aufriss-1zu1.typ docs/aufriss-1zu1.pdf
"""

from __future__ import annotations

import math
from pathlib import Path

from variante import ausgabe_docs
from build_model import (
    BOHRUNG_DURCHMESSER,
    SCHEIBE_KUNSTSTOFF_D,
    SPALT,
    massdaten,
    seitenansicht_daten,
)

ROOT = Path(__file__).resolve().parent.parent
OUT = ausgabe_docs() / "aufriss-kacheln"
TYP = ausgabe_docs() / "aufriss-1zu1.typ"

# --- Kachelraster -----------------------------------------------------------
A4_W, A4_H = 210.0, 297.0
CONTENT_X0, CONTENT_Y0 = 8.0, 21.0
CONTENT_W, CONTENT_H = 184.0, 256.0
STEP_X, STEP_Y = 168.0, 240.0
OVERLAP = 16.0
COLS, ROWS = 4, 4
GX, GY = -335.0, 876.0          # linke Kante Spalte 0, Oberkante Reihe 0

# Farben wie in der Vorlage
INK = "#2b2b2b"
GREY = "#5c5c5c"
BLUE = "#2A5DA8"
RED = "#C2185B"
DARKRED = "#9d2f23"
WOOD_A = "#E3C8B5"
WOOD_B = "#EEDACE"
WOOD_K = "#D8BCA9"
WOOD_LINE = "#3a2f28"
BROWN = "#7a6a5c"
PASS = "#1B7F5A"

# --- Geometrie aus tools/build_model.py (Modell-Koordinaten, mm, v nach oben)
SEITEN = seitenansicht_daten()
MASSE = massdaten()
DOKUMENT_TITEL = MASSE.get("variante_titel", "Hackbrettständer")


def _bild(p) -> tuple[float, float]:
    """Modell-Seitenriss (y, z) -> Aufriss-Koordinaten (x = -y, v = z)."""
    return (-p[0], p[1])


POLY_A = [_bild(p) for p in SEITEN["poly_a"]]
POLY_B = [_bild(p) for p in SEITEN["poly_b"]]
POLY_KLOTZ = [_bild(p) for p in SEITEN["klotz"]]
SUPPORT_A = _bild(SEITEN["auflage_hinten"])
SUPPORT_B = _bild(SEITEN["auflage_vorn"])
CROSS = _bild(SEITEN["kreuzung"])
FOOT_A = _bild(SEITEN["fuss_a_mitte"])
FOOT_B = _bild(SEITEN["fuss_b_mitte"])
FUSS_AUSSEN_LINKS = _bild((SEITEN["fuss_b"][1], 0.0))
FUSS_AUSSEN_RECHTS = _bild((SEITEN["fuss_a"][0], 0.0))
TOP_A = ((POLY_A[2][0] + POLY_A[3][0]) / 2, (POLY_A[2][1] + POLY_A[3][1]) / 2)
TOP_B = ((POLY_B[2][0] + POLY_B[3][0]) / 2, (POLY_B[2][1] + POLY_B[3][1]) / 2)
X_MIN = min(p[0] for p in POLY_A + POLY_B + POLY_KLOTZ)
X_MAX = max(p[0] for p in POLY_A + POLY_B + POLY_KLOTZ)
Z_MAX = max(p[1] for p in POLY_A + POLY_B + POLY_KLOTZ)


def fmt(v: float) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".")


class Tile:
    def __init__(self, col: int, row: int):
        self.col = col
        self.row = row
        self.cell_left = GX + col * STEP_X
        self.cell_right = self.cell_left + STEP_X
        self.cell_top = GY - row * STEP_Y
        self.cell_bottom = self.cell_top - STEP_Y
        self.clip = []
        self.items = []
        self.top = []

    def P(self, x: float, v: float) -> tuple[float, float]:
        """Modell-mm -> Seiten-mm (Ursprung links oben)."""
        px = CONTENT_X0 + (x - (self.cell_left - OVERLAP / 2))
        py = CONTENT_Y0 + ((self.cell_top + OVERLAP / 2) - v)
        return px, py

    # -- Grundformen --------------------------------------------------------
    def line(self, a, b, color=INK, width=0.35, dash=None, target=None):
        x1, y1 = self.P(*a)
        x2, y2 = self.P(*b)
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        (self.items if target is None else target).append(
            f'<line x1="{fmt(x1)}" y1="{fmt(y1)}" x2="{fmt(x2)}" y2="{fmt(y2)}" '
            f'stroke="{color}" stroke-width="{fmt(width)}"{extra} stroke-linecap="butt"/>'
        )

    def poly(self, pts, fill="none", stroke=INK, width=0.35):
        ps = [self.P(*p) for p in pts]
        s = " ".join(f"{fmt(x)},{fmt(y)}" for x, y in ps)
        self.items.append(
            f'<polygon points="{s}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{fmt(width)}" stroke-linejoin="round"/>'
        )

    def circle(self, c, r, fill="none", stroke=INK, width=0.35, target=None):
        x, y = self.P(*c)
        (self.items if target is None else target).append(
            f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(r)}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{fmt(width)}"/>'
        )

    def text(self, pos, value, size, color=INK, weight="400", anchor="start",
             rotate: float | None = None, target=None):
        x, y = self.P(*pos)
        transform = f' transform="rotate({fmt(rotate)} {fmt(x)} {fmt(y)})"' if rotate is not None else ""
        (self.items if target is None else target).append(
            f'<text x="{fmt(x)}" y="{fmt(y)}" font-family="IBM Plex Sans" '
            f'font-size="{fmt(size)}" font-weight="{weight}" fill="{color}" '
            f'text-anchor="{anchor}"{transform}>{value}</text>'
        )

    def arrow(self, tip, angle_deg, color, length=5.6, half=1.9):
        """Gefüllte Pfeilspitze; Winkel in Modell-Koordinaten (CCW, v oben)."""
        a = math.radians(angle_deg)
        ux, uy = math.cos(a), math.sin(a)
        nx, ny = -uy, ux
        pts = [
            tip,
            (tip[0] - length * ux + half * nx, tip[1] - length * uy + half * ny),
            (tip[0] - length * ux - half * nx, tip[1] - length * uy - half * ny),
        ]
        self.poly(pts, fill=color, stroke=color, width=0.1)

    def polyline(self, pts, color=INK, width=0.35):
        ps = [self.P(*p) for p in pts]
        s = " ".join(f"{fmt(x)},{fmt(y)}" for x, y in ps)
        self.items.append(
            f'<polyline points="{s}" fill="none" stroke="{color}" '
            f'stroke-width="{fmt(width)}" stroke-linejoin="round" stroke-linecap="round"/>'
        )

    def arc(self, center, radius, a0_deg, a1_deg, color=INK, width=0.35, n=16):
        pts = []
        for i in range(n + 1):
            a = math.radians(a0_deg + (a1_deg - a0_deg) * i / n)
            pts.append((center[0] + radius * math.cos(a),
                        center[1] + radius * math.sin(a)))
        self.polyline(pts, color, width)

    # -- Zeichnung ----------------------------------------------------------
    def draw_geometry(self):
        # Bodenlinie mit Schraffur
        self.line((X_MIN - 110.0, 0.0), (X_MAX + 100.0, 0.0), INK, 0.6)
        x = X_MIN - 100.0
        while x <= X_MAX + 92.0:
            self.line((x, -1.2), (x - 8.4, -10.2), INK, 0.3)
            x += 16.8

        # Auflagenlinie (Brettauflage)
        dxs, dvs = SUPPORT_B[0] - SUPPORT_A[0], SUPPORT_B[1] - SUPPORT_A[1]
        ls = math.hypot(dxs, dvs)
        uxs, uvs = dxs / ls, dvs / ls
        self.line((SUPPORT_A[0] - 46.0 * uxs, SUPPORT_A[1] - 46.0 * uvs),
                  (SUPPORT_B[0] + 46.0 * uxs, SUPPORT_B[1] + 46.0 * uvs),
                  BROWN, 0.5, dash="8 6")

        # Rahmen B, Rahmen A, Klotz
        self.poly(POLY_B, fill=WOOD_B, stroke=WOOD_LINE, width=0.75)
        self.poly(POLY_A, fill=WOOD_A, stroke=WOOD_LINE, width=0.75)
        self.poly(POLY_KLOTZ, fill=WOOD_K, stroke=WOOD_LINE, width=0.7)

        # Auflagepunkte
        self.circle(SUPPORT_A, 4.26, fill="#ffffff", stroke=INK, width=0.55)
        self.circle(SUPPORT_B, 4.26, fill="#ffffff", stroke=INK, width=0.55)

        # Fußmitten
        self.circle(FOOT_A, 3.33, fill="#ffffff", stroke=RED, width=0.5)
        self.circle(FOOT_B, 3.33, fill="#ffffff", stroke=RED, width=0.5)

        # --- Planmaße (blau) ------------------------------------------------
        # 800 hinten
        x800 = X_MIN - 84.0
        self.line(SUPPORT_A, (x800, SUPPORT_A[1]), BLUE, 0.3)
        self.line((x800, 0.0), (x800, SUPPORT_A[1]), BLUE, 0.45)
        self.arrow((x800, 0.0), -90, BLUE)
        self.arrow((x800, SUPPORT_A[1]), 90, BLUE)
        self.text((x800 - 8.3, SUPPORT_A[1] / 2), MASSE["auflage_hinten"], 12.0, BLUE, "700", "middle", -90)
        self.text((x800 - 23.0, SUPPORT_A[1] / 2), "hinten", 7.0, BLUE, "400", "middle", -90)

        # 710 vorn
        x710 = X_MAX + 44.0
        self.line(SUPPORT_B, (x710, SUPPORT_B[1]), BLUE, 0.3)
        self.line((x710, 0.0), (x710, SUPPORT_B[1]), BLUE, 0.45)
        self.arrow((x710, 0.0), -90, BLUE)
        self.arrow((x710, SUPPORT_B[1]), 90, BLUE)
        self.text((x710 + 11.2, SUPPORT_B[1] / 2), MASSE["auflage_vorn"], 12.0, BLUE, "700", "middle", -90)
        self.text((x710 + 25.9, SUPPORT_B[1] / 2), "vorn", 7.0, BLUE, "400", "middle", -90)

        # Auflagenabstand waagerecht
        z320 = max(SUPPORT_A[1], SUPPORT_B[1]) + 32.0
        self.line(SUPPORT_A, (SUPPORT_A[0], z320 + 8.0), BLUE, 0.3)
        self.line(SUPPORT_B, (SUPPORT_B[0], z320 + 8.0), BLUE, 0.3)
        self.line((SUPPORT_A[0], z320), (SUPPORT_B[0], z320), BLUE, 0.45)
        self.arrow((SUPPORT_A[0], z320), 180, BLUE)
        self.arrow((SUPPORT_B[0], z320), 0, BLUE)
        self.text(((SUPPORT_A[0] + SUPPORT_B[0]) / 2, z320 + 10.0),
                  MASSE["auflage_abstand"], 12.0, BLUE, "700", "middle")

        # Kreuzungshöhe
        self.line((CROSS[0], 0.0), CROSS, BLUE, 0.45)
        self.arrow((CROSS[0], 0.0), -90, BLUE)
        self.arrow(CROSS, 90, BLUE)
        self.text((CROSS[0] - 8.3, CROSS[1] / 2), MASSE["kreuzung"], 12.0, BLUE, "700", "middle", -90)

        # --- Winkel ---------------------------------------------------------
        self.line(SUPPORT_A, (SUPPORT_A[0] + 78.0, SUPPORT_A[1]), BROWN, 0.28, dash="4 4")
        self.arc(SUPPORT_A, 64.0, -SEITEN["brett_neigung"], 0.0, INK, 0.35)
        self.text((SUPPORT_A[0] + 66.2, SUPPORT_A[1] - 26.6),
                  f"{MASSE['brett_neigung']}°", 9.0, INK, "600")
        ang_b = math.degrees(math.atan2(CROSS[1] - FOOT_B[1], CROSS[0] - FOOT_B[0]))
        ang_a = math.degrees(math.atan2(CROSS[1] - FOOT_A[1], CROSS[0] - FOOT_A[0]))
        self.arc(CROSS, 50.0, ang_b, ang_a, INK, 0.35)
        self.text((CROSS[0], CROSS[1] + 57.0),
                  f"≈ {MASSE['oeffnung']}°", 9.0, INK, "600", "middle")

        # --- Flach gemessene Bohrmitten -------------------------------------
        # B (vorn): Fußmitte -> Kreuzung, nach außen versetzt
        dxb, dvb = CROSS[0] - FOOT_B[0], CROSS[1] - FOOT_B[1]
        lb = math.hypot(dxb, dvb)
        nb = (-dvb / lb, dxb / lb)
        fb = (FOOT_B[0] + 28.0 * nb[0], FOOT_B[1] + 28.0 * nb[1])
        cb = (CROSS[0] + 28.0 * nb[0], CROSS[1] + 28.0 * nb[1])
        self.line((FOOT_B[0] - 3.0 * nb[0], FOOT_B[1] - 3.0 * nb[1]),
                  (fb[0] + 3.0 * nb[0], fb[1] + 3.0 * nb[1]), RED, 0.25)
        self.line((CROSS[0] - 3.0 * nb[0], CROSS[1] - 3.0 * nb[1]),
                  (cb[0] + 3.0 * nb[0], cb[1] + 3.0 * nb[1]), RED, 0.25)
        self.line(fb, cb, RED, 0.55)
        self.arrow(fb, ang_b + 180, RED, 5.0, 1.7)
        self.arrow(cb, ang_b, RED, 5.0, 1.7)
        mb = ((fb[0] + cb[0]) / 2, (fb[1] + cb[1]) / 2)
        rot_b = -ang_b
        self.text((mb[0] + 12.0 * nb[0], mb[1] + 12.0 * nb[1]),
                  f"B (vorn): {MASSE['loch_abstand_b']} mm", 10.5, RED, "700", "middle", rot_b)
        self.text((mb[0] + 21.0 * nb[0], mb[1] + 21.0 * nb[1]),
                  "ab Mitte Fußgehrung", 5.6, RED, "500", "middle", rot_b)

        # A (hinten): Fußmitte -> Kreuzung, nach außen versetzt
        dxa, dva = CROSS[0] - FOOT_A[0], CROSS[1] - FOOT_A[1]
        la = math.hypot(dxa, dva)
        na = (dva / la, -dxa / la)
        fa = (FOOT_A[0] + 28.0 * na[0], FOOT_A[1] + 28.0 * na[1])
        ca = (CROSS[0] + 28.0 * na[0], CROSS[1] + 28.0 * na[1])
        self.line((FOOT_A[0] - 3.0 * na[0], FOOT_A[1] - 3.0 * na[1]),
                  (fa[0] + 3.0 * na[0], fa[1] + 3.0 * na[1]), RED, 0.25)
        self.line((CROSS[0] - 3.0 * na[0], CROSS[1] - 3.0 * na[1]),
                  (ca[0] + 3.0 * na[0], ca[1] + 3.0 * na[1]), RED, 0.25)
        self.line(fa, ca, RED, 0.55)
        self.arrow(fa, ang_a, RED, 5.0, 1.7)
        self.arrow(ca, ang_a + 180, RED, 5.0, 1.7)
        ma = ((fa[0] + ca[0]) / 2, (fa[1] + ca[1]) / 2)
        rot_a = 180.0 - ang_a
        self.text((ma[0] + 12.0 * na[0], ma[1] + 12.0 * na[1]),
                  f"A (hinten): {MASSE['loch_abstand_a']} mm", 10.5, RED, "700", "middle", rot_a)
        self.text((ma[0] + 21.0 * na[0], ma[1] + 21.0 * na[1]),
                  "ab Mitte Fußgehrung", 5.6, RED, "500", "middle", rot_a)

        # --- Fußmaße (unten) -------------------------------------------------
        xl = FUSS_AUSSEN_LINKS[0]
        xr = FUSS_AUSSEN_RECHTS[0]
        self.line((xl, 0.0), (xl, -59.0), RED, 0.28)
        self.line((xr, 0.0), (xr, -59.0), RED, 0.28)
        self.line((0.0, 0.0), (0.0, -59.0), RED, 0.28, dash="4 3")
        self.line((xl, -54.0), (0.0, -54.0), RED, 0.55)
        self.line((0.0, -54.0), (xr, -54.0), RED, 0.55)
        self.arrow((xl, -54.0), 180, RED, 5.0, 1.7)
        self.arrow((0.0, -54.0), 0, RED, 5.0, 1.7)
        self.arrow((0.0, -54.0), 180, RED, 5.0, 1.7)
        self.arrow((xr, -54.0), 0, RED, 5.0, 1.7)
        self.text((xl / 2, -45.0), MASSE["fuss_aussen_links"], 11.0, RED, "700", "middle")
        self.text((xr / 2, -45.0), MASSE["fuss_aussen_rechts"], 11.0, RED, "700", "middle")
        self.text((0.0, -77.0),
                  f"{MASSE['stand_tiefe']} mm außen  (Fußmitten {MASSE['fussmitten_abstand']} = "
                  f"{MASSE['fuss_mitte_b']} + {MASSE['fuss_mitte_a']})",
                  9.2, RED, "700", "middle")

        # --- Beschriftung ----------------------------------------------------
        # Rahmen A / B
        self.text((X_MIN - 8.0, Z_MAX + 39.0),
                  f"A (hinten) · {MASSE['rahmen_a_b']} × {MASSE['rahmen_a_h']}",
                  9.5, INK, "700", "end")
        self.text((X_MIN - 8.0, Z_MAX + 25.0),
                  f"Holm {MASSE['holm_a']} · Neigung {MASSE['neigung_a']}° "
                  f"(Säge {MASSE['saege_a']}°)",
                  5.3, GREY, "400", "end")
        self.text((X_MAX + 8.0, Z_MAX + 39.0),
                  f"B (vorn) · {MASSE['rahmen_b_b']} × {MASSE['rahmen_b_h']}",
                  9.5, INK, "700", "start")
        self.text((X_MAX + 8.0, Z_MAX + 25.0),
                  f"Holm {MASSE['holm_b']} · Neigung {MASSE['neigung_b']}° "
                  f"(Säge {MASSE['saege_b']}°)",
                  5.3, GREY, "400", "start")

        # Neigung entlang der Holme
        for foot, top, key in ((FOOT_A, TOP_A, "a"), (FOOT_B, TOP_B, "b")):
            dx, dv = top[0] - foot[0], top[1] - foot[1]
            ll = math.hypot(dx, dv)
            ux, uv = dx / ll, dv / ll
            nx, nv = -uv, ux
            px = foot[0] + 0.58 * dx + 22.0 * nx * (1 if key == "a" else -1)
            pv = foot[1] + 0.58 * dv + 22.0 * nv * (1 if key == "a" else -1)
            rot = -math.degrees(math.atan2(dv, dx))
            if key == "a":
                rot += 180.0
            self.text((px, pv),
                      f"Neigung {MASSE['neigung_' + key]}° (Säge {MASSE['saege_' + key]}°)",
                      6.1, GREY, "400", "middle", rot)

        # Fußgehrung
        self.text((FOOT_B[0] + 85.0, 40.0),
                  f"B-Fuß: Gehrung {MASSE['saege_b']}°", 6.6, "#444444",
                  "500", "middle")
        self.text((FOOT_A[0] - 85.0, 40.0),
                  f"A-Fuß: Gehrung {MASSE['saege_a']}°", 6.6, "#444444",
                  "500", "middle")

        # Kreuzung
        kx, kv = CROSS[0] + 55.4, CROSS[1]
        self.text((kx, kv - 20.8), f"Kreuzung {MASSE['kreuzung']} mm", 9.0, DARKRED, "700")
        self.text((kx, kv - 35.3),
                  f"2 × M8 · Loch Ø {MASSE['loch_dm']} · {MASSE['spalt']} mm Spalt",
                  6.8, DARKRED, "400")
        self.text((kx, kv - 47.3),
                  f"Kunststoffscheibe {MASSE['scheibe_kunststoff_d']} × "
                  f"{MASSE['scheibe_bohrung']}",
                  6.8, DARKRED, "400")
        self.line((CROSS[0] + 7.4, CROSS[1] - 4.6), (CROSS[0] + 51.7, CROSS[1] - 26.3),
                  DARKRED, 0.4)
        self.circle(CROSS, SCHEIBE_KUNSTSTOFF_D / 2.0, fill="#ffffff",
                    stroke="#B23A2B", width=0.8)
        self.circle(CROSS, BOHRUNG_DURCHMESSER / 2.0, fill="#B23A2B",
                    stroke="#B23A2B", width=0.2)

    # -- Kachelrahmen ------------------------------------------------------
    def draw_passmark(self, x_model, v_model, target=None):
        x, y = self.P(x_model, v_model)
        target = self.top if target is None else target
        arm = 4.5
        target.append(
            f'<g stroke="{PASS}" stroke-width="0.32" fill="none">'
            f'<line x1="{fmt(x - arm)}" y1="{fmt(y)}" x2="{fmt(x + arm)}" y2="{fmt(y)}"/>'
            f'<line x1="{fmt(x)}" y1="{fmt(y - arm)}" x2="{fmt(x)}" y2="{fmt(y + arm)}"/>'
            f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="2.3"/>'
            f'</g>'
        )

    def draw_frame(self, number: int, total: int):
        # Kopfzeile
        self.top.append(
            f'<text x="9" y="12.6" font-family="IBM Plex Sans" font-size="3.4" '
            f'font-weight="700" fill="{INK}">{DOKUMENT_TITEL} · Aufriss 1:1 · Seitenansicht X-Bock</text>'
            f'<text x="9" y="17.2" font-family="IBM Plex Sans" font-size="2.15" '
            f'fill="{GREY}">Maße in mm · Rahmen A hinten {MASSE["rahmen_a_b"]} × {MASSE["rahmen_a_h"]} · '
            f'Rahmen B vorn {MASSE["rahmen_b_b"]} × {MASSE["rahmen_b_h"]} · '
            f'Bauteile {MASSE["breite"]} × {MASSE["staerke"]} · '
            f'Fußgehrung {MASSE["saege_a"]}° / {MASSE["saege_b"]}°</text>'
            f'<text x="191" y="13.0" font-family="IBM Plex Sans" font-size="4.2" '
            f'font-weight="700" fill="{INK}" text-anchor="end">Kachel {number} / {total}</text>'
            f'<text x="191" y="17.4" font-family="IBM Plex Sans" font-size="2.3" '
            f'fill="{GREY}" text-anchor="end">Reihe {self.row + 1} von {ROWS} · Spalte {self.col + 1} von {COLS}</text>'
        )
        # Kopf-/Fußlinie und gestrichelte Trimmlinie (Druckbereich 184 × 256 mm)
        self.top.append(
            f'<line x1="8" y1="19.5" x2="192" y2="19.5" stroke="#bbbbbb" stroke-width="0.2"/>'
            f'<line x1="8" y1="277.8" x2="192" y2="277.8" stroke="#bbbbbb" stroke-width="0.2"/>'
            f'<rect x="{CONTENT_X0}" y="{CONTENT_Y0}" width="{CONTENT_W}" height="{CONTENT_H}" '
            f'fill="none" stroke="#8a8a8a" stroke-width="0.18" stroke-dasharray="2.2 1.6"/>'
        )
        # Fußzeile
        self.top.append(
            f'<text x="9" y="281.8" font-family="IBM Plex Sans" font-size="2.15" fill="#444">'
            f'Drucken: 100 % / „Tatsächliche Größe“ – keine Seitenanpassung, kein „Fit to page“.</text>'
            f'<text x="191" y="281.8" font-family="IBM Plex Sans" font-size="2.15" fill="#444" '
            f'text-anchor="end">{self.neighbours()}</text>'
            f'<text x="9" y="285.6" font-family="IBM Plex Sans" font-size="2.15" fill="#444">'
            f'An der Trimmlinie beschneiden, dann an den Passkreuzen ausrichten (Überlappung 16 mm).</text>'
            f'<text x="191" y="285.6" font-family="IBM Plex Sans" font-size="2.15" fill="#444" '
            f'text-anchor="end">Kontrollmaß rechts: 200 mm – mit dem Lineal prüfen.</text>'
        )
        # 200-mm-Kontrollmaß im rechten Randstreifen
        x = 199.0
        y0, y1 = 45.0, 245.0
        parts = [
            f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="{INK}" stroke-width="0.45"/>',
            f'<line x1="{x - 2.5}" y1="{y0}" x2="{x + 2.5}" y2="{y0}" stroke="{INK}" stroke-width="0.45"/>',
            f'<line x1="{x - 2.5}" y1="{y1}" x2="{x + 2.5}" y2="{y1}" stroke="{INK}" stroke-width="0.45"/>',
        ]
        for i in range(1, 20):
            y = y0 + i * 10.0
            length = 2.5 if i % 5 == 0 else 1.5
            parts.append(f'<line x1="{fmt(x - length)}" y1="{fmt(y)}" x2="{x}" y2="{fmt(y)}" '
                         f'stroke="{INK}" stroke-width="0.3"/>')
        parts.append(
            f'<text x="199" y="40.5" font-family="IBM Plex Sans" font-size="2.2" fill="{INK}" '
            f'text-anchor="middle">0</text>'
            f'<text x="199" y="251" font-family="IBM Plex Sans" font-size="2.2" fill="{INK}" '
            f'text-anchor="middle">200</text>'
            f'<text x="194.6" y="145" font-family="IBM Plex Sans" font-size="2.5" '
            f'font-weight="700" fill="{INK}" text-anchor="middle" '
            f'transform="rotate(-90 194.6 145)">Kontrollmaß 200 mm</text>'
        )
        self.top.extend(parts)

    def neighbours(self) -> str:
        parts = []
        if self.row > 0:
            parts.append(f"oben Kachel {self.number_of(self.col, self.row - 1)}")
        if self.row < ROWS - 1:
            parts.append(f"unten Kachel {self.number_of(self.col, self.row + 1)}")
        if self.col > 0:
            parts.append(f"links Kachel {self.number_of(self.col - 1, self.row)}")
        if self.col < COLS - 1:
            parts.append(f"rechts Kachel {self.number_of(self.col + 1, self.row)}")
        return "Anschluss: " + " · ".join(parts) if parts else "Einzelkachel"

    @staticmethod
    def number_of(col: int, row: int) -> int:
        return row * COLS + col + 1

    def draw_passmarks(self):
        # Vier Passkreuze an den Ecken der eigenen Rasterzelle. Jede Ecke
        # teilt sich die Kachel mit den Nachbarn; beim Übereinanderlegen
        # müssen die Kreuze deckungsgleich zur Deckung kommen.
        for x, v in ((self.cell_left, self.cell_bottom), (self.cell_right, self.cell_bottom),
                     (self.cell_left, self.cell_top), (self.cell_right, self.cell_top)):
            self.draw_passmark(x, v)

    def svg(self, number: int, total: int) -> str:
        self.draw_geometry()
        self.draw_passmarks()
        self.draw_frame(number, total)
        body = "\n  ".join(self.items)
        top = "\n  ".join(self.top)
        return (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{A4_W}mm" height="{A4_H}mm" '
            f'viewBox="0 0 {A4_W} {A4_H}">\n'
            f'  <defs><clipPath id="content"><rect x="{CONTENT_X0}" y="{CONTENT_Y0}" '
            f'width="{CONTENT_W}" height="{CONTENT_H}"/></clipPath></defs>\n'
            f'  <rect x="0" y="0" width="{A4_W}" height="{A4_H}" fill="#ffffff"/>\n'
            f'  <g clip-path="url(#content)">\n  {body}\n  </g>\n'
            f'  {top}\n</svg>\n'
        )


def overview_svg() -> str:
    """Übersichtsblatt: Kachelplan, Anleitung, Maße und Hinweise."""
    parts = []
    parts.append(f'<rect x="0" y="0" width="{A4_W}" height="{A4_H}" fill="#ffffff"/>')
    # Kopf
    parts.append(
        f'<text x="14" y="20" font-family="IBM Plex Sans" font-size="7" font-weight="700" fill="{INK}">'
        f'{DOKUMENT_TITEL}</text>'
        f'<text x="14" y="26.2" font-family="IBM Plex Sans" font-size="4.2" font-weight="700" fill="{INK}">'
        f'Aufriss 1:1 für die Werkstatt</text>'
        f'<text x="14" y="31.6" font-family="IBM Plex Sans" font-size="3.1" fill="{GREY}">'
        f'Seitenansicht (X-Bock) · 16 A4-Kacheln (4 × 4) · Überlappung 16 mm · Blatt 0: Übersicht, nicht Teil des 1:1-Risses</text>'
        f'<line x1="14" y1="34.5" x2="192" y2="34.5" stroke="#bbbbbb" stroke-width="0.3"/>'
    )
    # Kachelplan 4x4
    left, top, cw, ch, gap = 14.0, 46.0, 24.0, 16.0, 2.0
    parts.append(f'<text x="{left}" y="{top - 4}" font-family="IBM Plex Sans" font-size="3.6" '
                 f'font-weight="700" fill="{INK}">Kachelplan (Reihen von oben, Spalten von links)</text>')
    for r in range(ROWS):
        for c in range(COLS):
            n = r * COLS + c + 1
            x = left + c * (cw + gap)
            y = top + r * (ch + gap)
            parts.append(
                f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="#f4f1ec" stroke="{INK}" stroke-width="0.35"/>'
                f'<text x="{x + cw / 2}" y="{y + ch / 2 + 1.2}" font-family="IBM Plex Sans" font-size="4" '
                f'font-weight="700" fill="{INK}" text-anchor="middle">Kachel {n}</text>'
                f'<text x="{x + cw / 2}" y="{y + ch / 2 + 6}" font-family="IBM Plex Sans" font-size="1.9" '
                f'fill="{GREY}" text-anchor="middle">Reihe {r + 1} · Spalte {c + 1}</text>'
            )
    # Anleitung rechts
    tx = 128.0
    ty = 42.0
    steps = [
        ("Drucken", "Alle 16 Kachelseiten auf A4 mit 100 % / „Tatsächliche Größe“ drucken. Kein „Fit to page“, keine Randeinstellung „Anpassen“."),
        ("Kontrollmaß", "Auf jeder Seite rechts die 200-mm-Strecke mit dem Lineal prüfen. Misst sie nicht genau 200 mm, den Drucker auf 100 % stellen."),
        ("Zusammenlegen", "Jede Kachel zuerst an der grauen gestrichelten Trimmlinie auf 184 × 256 mm beschneiden. Dann so übereinanderlegen, dass die grünen Passkreuze (Kreuz mit Kreis) der Nachbarseiten deckungsgleich liegen. Die Kacheln überlappen 16 mm."),
        ("Verbinden", "Von links nach rechts, dann von oben nach unten zusammenkleben. Anschluss und Nummer der Nachbarkacheln stehen in der Fußzeile jeder Seite."),
        ("Prüfen", "Die durchgehenden Linien der Rahmen und der Maße kontrollieren; die Kacheln nennen dieselben Maße wie tools/build_model.py."),
    ]
    for i, (head, body) in enumerate(steps, 1):
        parts.append(
            f'<text x="{tx}" y="{ty}" font-family="IBM Plex Sans" font-size="3.0" font-weight="700" fill="{INK}">{i}. {head}</text>'
        )
        # einfacher Umbruch
        words = body.split()
        lines, cur = [], ""
        for w in words:
            test = (cur + " " + w).strip()
            if len(test) * 1.52 > 62:
                lines.append(cur)
                cur = w
            else:
                cur = test
        if cur:
            lines.append(cur)
        for ln in lines:
            ty += 4.1
            parts.append(f'<text x="{tx}" y="{ty}" font-family="IBM Plex Sans" font-size="2.65" fill="#333333">{ln}</text>')
        ty += 7.0

    # Hinweise aus der Vorlage
    hy = 124.0
    parts.append(f'<text x="14" y="{hy}" font-family="IBM Plex Sans" font-size="3.8" font-weight="700" fill="{INK}">Maße und Hinweise (Seitenansicht)</text>')
    m = MASSE
    notes = [
        ("RAHMEN", [
            f"A hinten: {m['rahmen_a_b']} × {m['rahmen_a_h']} mm · Holm {m['holm_a']} mm · "
            f"Neigung {m['neigung_a']}° (Säge {m['saege_a']}°)",
            f"B vorn: {m['rahmen_b_b']} × {m['rahmen_b_h']} mm · Holm {m['holm_b']} mm · "
            f"Neigung {m['neigung_b']}° (Säge {m['saege_b']}°)",
        ]),
        ("STELLUNG", [
            f"Auflagen: hinten {m['auflage_hinten']} mm (Oberkante A) · vorn "
            f"{m['auflage_vorn']} mm (Klötze {m['klotz']} × {m['klotz']}) · "
            f"{m['auflage_abstand']} mm auseinander",
            f"Brettauflage {m['brett_neigung']}° · Öffnung ≈ {m['oeffnung']}° · "
            f"Kreuzung/Bolzen {m['kreuzung']} mm über Boden · Kette begrenzt die Öffnung",
            f"Stellmaß {m['stellmass_b']} × {m['stellmass_t']} × {m['stellmass_h']} mm (B × T × H) · "
            f"Fußspannweite außen {m['stand_tiefe']} mm ({m['fuss_aussen_links']} + "
            f"{m['fuss_aussen_rechts']}), Fußmitten {m['fussmitten_abstand']} mm",
            f"Untere Riegel: A UK {m['riegel_a_uk']} mm ab Fuß ({m['riegel_a_licht']} mm über Boden) · "
            f"B UK {m['riegel_b_uk']} mm ab Fuß",
        ]),
        ("BOHREN / BESCHLÄGE", [
            f"2 × M8-Gewindestange {m['bolzen_len']} mm · Loch Ø {m['loch_dm']} waagerecht durch "
            f"{m['breite']} + {m['spalt']} + {m['breite']} = {m['bohrlaenge']} mm Holz",
            f"{m['spalt']} mm Spalt mit Kunststoffscheibe {m['scheibe_kunststoff_d']} × "
            f"{m['scheibe_bohrung']} · außen Scheiben {m['scheibe_aussen_d']} × "
            f"{m['scheibe_bohrung']} + Stoppmuttern",
        ]),
        ("UMRECHNUNG / ACHTUNG", [
            f"Flachmaß = {m['kreuzung']} / cos(Neigung) ab Mitte Fußgehrung: A "
            f"{m['loch_abstand_a']} mm · B {m['loch_abstand_b']} mm",
            f"Achtung: die {m['kreuzung_scharf']}-mm-Kreuzungszone der Rahmenzeichnungen "
            f"(Mitte {m['kreuzung_lokal_a']} / {m['kreuzung_lokal_b']}) ist das Modell ohne Fußgehrung",
            f"und mit {m['staerke']}-mm-Klotzversatz bei B – nicht als Bohrmittel für B verwenden.",
        ]),
    ]
    y = hy + 8.0
    for head, rows in notes:
        parts.append(f'<text x="14" y="{y}" font-family="IBM Plex Sans" font-size="3.1" font-weight="700" fill="{BLUE}">{head}</text>')
        y += 5.0
        for row in rows:
            words = row.split()
            lines, cur = [], ""
            for w in words:
                test = (cur + " " + w).strip()
                if len(test) * 1.48 > 108:
                    lines.append(cur)
                    cur = w
                else:
                    cur = test
            if cur:
                lines.append(cur)
            for ln in lines:
                parts.append(f'<text x="18" y="{y}" font-family="IBM Plex Sans" font-size="2.65" fill="#333333">• {ln}</text>')
                y += 4.0
        y += 3.0

    # Übergabe / Datei-Hinweis
    parts.append(
        f'<text x="14" y="277.0" font-family="IBM Plex Sans" font-size="2.5" fill="{GREY}">'
        f'Erzeugt mit tools/make_aufriss.py · Quelle: tools/build_model.py · 1:1 (1 mm auf dem Papier = 1 mm am Werkstück)</text>'
    )
    # Kontrollmaß wie auf jeder Kachel
    x = 199.0
    y0, y1 = 45.0, 245.0
    parts.append(f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="{INK}" stroke-width="0.45"/>')
    parts.append(f'<line x1="{x - 2.5}" y1="{y0}" x2="{x + 2.5}" y2="{y0}" stroke="{INK}" stroke-width="0.45"/>')
    parts.append(f'<line x1="{x - 2.5}" y1="{y1}" x2="{x + 2.5}" y2="{y1}" stroke="{INK}" stroke-width="0.45"/>')
    for i in range(1, 20):
        yy = y0 + i * 10.0
        length = 2.5 if i % 5 == 0 else 1.5
        parts.append(f'<line x1="{fmt(x - length)}" y1="{fmt(yy)}" x2="{x}" y2="{fmt(yy)}" stroke="{INK}" stroke-width="0.3"/>')
    parts.append(
        f'<text x="199" y="40.5" font-family="IBM Plex Sans" font-size="2.2" fill="{INK}" text-anchor="middle">0</text>'
        f'<text x="199" y="251" font-family="IBM Plex Sans" font-size="2.2" fill="{INK}" text-anchor="middle">200</text>'
        f'<text x="194.6" y="145" font-family="IBM Plex Sans" font-size="2.5" font-weight="700" fill="{INK}" '
        f'text-anchor="middle" transform="rotate(-90 194.6 145)">Kontrollmaß 200 mm</text>'
    )

    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{A4_W}mm" height="{A4_H}mm" '
        f'viewBox="0 0 {A4_W} {A4_H}">\n'
        + "\n".join("  " + p for p in parts)
        + "\n</svg>\n"
    )


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "uebersicht.svg").write_text(overview_svg(), encoding="utf-8")
    images = ['uebersicht.svg']
    total = COLS * ROWS
    number = 0
    for row in range(ROWS):
        for col in range(COLS):
            number += 1
            tile = Tile(col, row)
            name = f"kachel-{number:02d}.svg"
            (OUT / name).write_text(tile.svg(number, total), encoding="utf-8")
            images.append(name)

    lines = [
        "// Erzeugt von tools/make_aufriss.py – nicht von Hand ändern.",
        f'#set document(title: "{DOKUMENT_TITEL} – Aufriss 1:1 (A4-Kacheln)")',
        "#set page(width: 210mm, height: 297mm, margin: 0pt)",
    ]
    for i, name in enumerate(images):
        if i:
            lines.append("#pagebreak()")
        lines.append(f'#image("aufriss-kacheln/{name}", width: 210mm, height: 297mm)')
    TYP.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {len(images)} SVGs, {TYP.relative_to(ROOT)} geschrieben")


if __name__ == "__main__":
    main()
