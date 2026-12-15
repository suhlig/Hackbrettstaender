#!/usr/bin/env python3
"""Erzeugt den 1:1-Aufriss (Seitenansicht X-Bock) als A4-Kacheln.

Die Geometrie entspricht der Vorlage ``tmp/hackbrettstaender-seite.svg``,
in Modell-Millimetern (1 SVG-Millimeter = 1 mm auf dem Papier). Jede Kachel
ist eine A4-Seite mit Überlappung, Kachelnummer, Passkreuzen und einem
200-mm-Kontrollmaß. Zusätzlich entsteht eine Übersichtsseite mit dem
Kachelplan und den Hinweisen.

    python3 tools/make_aufriss.py
    typst compile docs/aufriss-1zu1.typ docs/aufriss-1zu1.pdf
"""

from __future__ import annotations

import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "aufriss-kacheln"
TYP = ROOT / "docs" / "aufriss-1zu1.typ"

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

# --- Geometrie aus der Vorlage (Modell-Koordinaten, mm, v nach oben) --------
POLY_A = [(132.87, 0.0), (152.31, 0.0), (-172.31, 803.33), (-188.98, 796.67)]
POLY_B = [(-166.94, 0.0), (-147.22, 0.0), (180.28, 735.56), (163.89, 742.87)]
POLY_KLOTZ = [(147.59, 706.30), (131.11, 713.70), (114.81, 677.13), (131.30, 669.81)]
SUPPORT_A = (-180.65, 800.0)
SUPPORT_B = (139.35, 710.0)
CROSS = (0.0, 352.78)
FOOT_A = (142.59, 0.0)
FOOT_B = (-157.04, 0.0)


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
        self.line((-300.0, 0.0), (282.0, 0.0), INK, 0.6)
        x = -291.0
        while x <= 274.0:
            self.line((x, -1.2), (x - 8.4, -10.2), INK, 0.3)
            x += 16.8

        # Auflagenlinie (Brettauflage 15,7°)
        self.line((-226.85, 812.96), (189.44, 695.93), BROWN, 0.5, dash="8 6")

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
        self.line(SUPPORT_A, (-279.63, 800.0), BLUE, 0.3)
        self.line((-272.69, 0.0), (-272.69, 800.0), BLUE, 0.45)
        self.arrow((-272.69, 0.0), -90, BLUE)
        self.arrow((-272.69, 800.0), 90, BLUE)
        self.text((-281.0, 400.0), "800", 12.0, BLUE, "700", "middle", -90)
        self.text((-295.8, 400.0), "hinten", 7.0, BLUE, "400", "middle", -90)

        # 710 vorn
        self.line(SUPPORT_B, (231.39, 710.0), BLUE, 0.3)
        self.line((224.35, 0.0), (224.35, 710.0), BLUE, 0.45)
        self.arrow((224.35, 0.0), -90, BLUE)
        self.arrow((224.35, 710.0), 90, BLUE)
        self.text((235.5, 355.0), "710", 12.0, BLUE, "700", "middle", -90)
        self.text((250.3, 355.0), "vorn", 7.0, BLUE, "400", "middle", -90)

        # 320 (Auflagenabstand waagerecht)
        self.line(SUPPORT_A, (-180.65, 840.0), BLUE, 0.3)
        self.line(SUPPORT_B, (139.35, 840.0), BLUE, 0.3)
        self.line((-180.65, 832.0), (139.35, 832.0), BLUE, 0.45)
        self.arrow((-180.65, 832.0), 180, BLUE)
        self.arrow((139.35, 832.0), 0, BLUE)
        self.text((-20.65, 842.0), "320", 12.0, BLUE, "700", "middle")

        # 353 (Kreuzungshöhe)
        self.line((0.0, 0.0), (0.0, 352.78), BLUE, 0.45)
        self.arrow((0.0, 0.0), -90, BLUE)
        self.arrow((0.0, 352.78), 90, BLUE)
        self.text((-8.3, 176.4), "353", 12.0, BLUE, "700", "middle", -90)

        # --- Winkel ---------------------------------------------------------
        self.line(SUPPORT_A, (-102.69, 800.0), BROWN, 0.28, dash="4 4")
        self.arc(SUPPORT_A, 64.0, -15.7, 0.0, INK, 0.35)
        self.text((-114.5, 773.4), "15,7°", 9.0, INK, "600")
        self.arc(CROSS, 50.0, 66.0, 112.0, INK, 0.35)
        self.text((0.0, 410.2), "≈ 46°", 9.0, INK, "600", "middle")

        # --- Flach gemessene Bohrmitten (magenta) ---------------------------
        # B (vorn): Fußmitte -> Kreuzung, nach außen versetzt
        dxb, dvb = CROSS[0] - FOOT_B[0], CROSS[1] - FOOT_B[1]
        lb = math.hypot(dxb, dvb)
        nb = (-dvb / lb, dxb / lb)              # nach links/oben außen
        fb = (FOOT_B[0] + 28.0 * nb[0], FOOT_B[1] + 28.0 * nb[1])
        cb = (CROSS[0] + 28.0 * nb[0], CROSS[1] + 28.0 * nb[1])
        self.line((FOOT_B[0] - 3.0 * nb[0], FOOT_B[1] - 3.0 * nb[1]),
                  (fb[0] + 3.0 * nb[0], fb[1] + 3.0 * nb[1]), RED, 0.25)
        self.line((CROSS[0] - 3.0 * nb[0], CROSS[1] - 3.0 * nb[1]),
                  (cb[0] + 3.0 * nb[0], cb[1] + 3.0 * nb[1]), RED, 0.25)
        self.line(fb, cb, RED, 0.55)
        ang_b = math.degrees(math.atan2(dvb, dxb))
        self.arrow(fb, ang_b + 180, RED, 5.0, 1.7)
        self.arrow(cb, ang_b, RED, 5.0, 1.7)
        mb = ((fb[0] + cb[0]) / 2, (fb[1] + cb[1]) / 2)
        self.text((mb[0] + 12.0 * nb[0], mb[1] + 12.0 * nb[1]),
                  "B (vorn): 386 mm", 10.5, RED, "700", "middle", -66)
        self.text((mb[0] + 21.0 * nb[0], mb[1] + 21.0 * nb[1]),
                  "ab Mitte Fußgehrung", 5.6, RED, "500", "middle", -66)

        # A (hinten): Fußmitte -> Kreuzung, nach außen versetzt
        dxa, dva = CROSS[0] - FOOT_A[0], CROSS[1] - FOOT_A[1]
        la = math.hypot(dxa, dva)
        na = (dva / la, -dxa / la)              # nach rechts/oben außen
        fa = (FOOT_A[0] + 28.0 * na[0], FOOT_A[1] + 28.0 * na[1])
        ca = (CROSS[0] + 28.0 * na[0], CROSS[1] + 28.0 * na[1])
        self.line((FOOT_A[0] - 3.0 * na[0], FOOT_A[1] - 3.0 * na[1]),
                  (fa[0] + 3.0 * na[0], fa[1] + 3.0 * na[1]), RED, 0.25)
        self.line((CROSS[0] - 3.0 * na[0], CROSS[1] - 3.0 * na[1]),
                  (ca[0] + 3.0 * na[0], ca[1] + 3.0 * na[1]), RED, 0.25)
        self.line(fa, ca, RED, 0.55)
        ang_a = math.degrees(math.atan2(dva, dxa))  # ~112 deg
        self.arrow(fa, ang_a, RED, 5.0, 1.7)
        self.arrow(ca, ang_a + 180, RED, 5.0, 1.7)
        ma = ((fa[0] + ca[0]) / 2, (fa[1] + ca[1]) / 2)
        self.text((ma[0] + 12.0 * na[0], ma[1] + 12.0 * na[1]),
                  "A (hinten): 381 mm", 10.5, RED, "700", "middle", 68)
        self.text((ma[0] + 21.0 * na[0], ma[1] + 21.0 * na[1]),
                  "ab Mitte Fußgehrung", 5.6, RED, "500", "middle", 68)

        # --- Fußmaße (unten) -------------------------------------------------
        self.line((-166.94, 0.0), (-166.94, -59.0), RED, 0.28)
        self.line((152.31, 0.0), (152.31, -59.0), RED, 0.28)
        self.line((0.0, 0.0), (0.0, -59.0), RED, 0.28, dash="4 3")
        self.line((-166.94, -54.0), (0.0, -54.0), RED, 0.55)
        self.line((0.0, -54.0), (152.31, -54.0), RED, 0.55)
        self.arrow((-166.94, -54.0), 180, RED, 5.0, 1.7)
        self.arrow((0.0, -54.0), 0, RED, 5.0, 1.7)
        self.arrow((0.0, -54.0), 180, RED, 5.0, 1.7)
        self.arrow((152.31, -54.0), 0, RED, 5.0, 1.7)
        self.text((-83.47, -45.0), "167", 11.0, RED, "700", "middle")
        self.text((76.16, -45.0), "152", 11.0, RED, "700", "middle")
        self.text((-7.3, -77.0), "319 mm außen  (Fußmitten 300 = 157 + 143)",
                  9.2, RED, "700", "middle")

        # --- Beschriftung ----------------------------------------------------
        # Rahmen A / B
        self.text((-196.0, 842.0), "A (hinten) · 400 × 865", 9.5, INK, "700", "end")
        self.text((-196.0, 828.0), "Holm 825 · Neigung 21,8° (Säge 22°)", 5.3, GREY, "400", "end")
        self.text((195.0, 842.0), "B (vorn) · 484 × 823", 9.5, INK, "700", "start")
        self.text((195.0, 828.0), "Holm 783 · 24,3° (Säge 24°)", 5.3, GREY, "400", "start")

        # Neigung entlang der Holme
        self.text((-126.8, 563.9), "Neigung 21,8° (Säge 22°)", 6.1, GREY,
                  "400", "middle", 68)
        self.text((122.0, 532.5), "Neigung 24,3° (Säge 24°)", 6.1, GREY,
                  "400", "middle", -66)

        # Fußgehrung
        self.text((-68.6, 40.0), "B-Fuß: Gehrung 24°", 6.6, "#444444",
                  "500", "middle")
        self.text((62.3, 40.0), "A-Fuß: Gehrung 22°", 6.6, "#444444",
                  "500", "middle")

        # Kreuzung
        self.text((55.4, 332.0), "Kreuzung 353 mm", 9.0, DARKRED, "700")
        self.text((55.4, 317.5), "2 × M8 · Loch Ø 8,5 · 2 mm Spalt",
                  6.8, DARKRED, "400")
        self.text((55.4, 305.5), "Kunststoffscheibe 17 × 8,4",
                  6.8, DARKRED, "400")
        # Hinweisführung und Kreuzungskreis zuletzt (verdeckt die Linien)
        self.line((7.41, 348.15), (51.67, 326.48), DARKRED, 0.4)
        self.circle(CROSS, 8.33, fill="#ffffff", stroke="#B23A2B", width=0.8)
        self.circle(CROSS, 2.41, fill="#B23A2B", stroke="#B23A2B", width=0.2)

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
            f'font-weight="700" fill="{INK}">Hackbrettständer · Aufriss 1:1 · Seitenansicht X-Bock</text>'
            f'<text x="9" y="17.2" font-family="IBM Plex Sans" font-size="2.15" '
            f'fill="{GREY}">Maße in mm · Rahmen A hinten 400 × 865 · Rahmen B vorn 484 × 823 · '
            f'Bauteile 40 × 18 · Fußgehrung 22° / 24°</text>'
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
        f'<text x="14" y="22" font-family="IBM Plex Sans" font-size="7" font-weight="700" fill="{INK}">'
        f'Hackbrettständer — Aufriss 1:1 für die Werkstatt</text>'
        f'<text x="14" y="29.5" font-family="IBM Plex Sans" font-size="3.1" fill="{GREY}">'
        f'Seitenansicht (X-Bock) · 16 A4-Kacheln (4 × 4) · Überlappung 16 mm · Blatt 0: Übersicht, nicht Teil des 1:1-Risses</text>'
        f'<line x1="14" y1="33.5" x2="192" y2="33.5" stroke="#bbbbbb" stroke-width="0.3"/>'
    )
    # Kachelplan 4x4
    left, top, cw, ch, gap = 14.0, 42.0, 24.0, 16.0, 2.0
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
    ty = 38.5
    steps = [
        ("Drucken", "Alle 16 Kachelseiten auf A4 mit 100 % / „Tatsächliche Größe“ drucken. Kein „Fit to page“, keine Randeinstellung „Anpassen“."),
        ("Kontrollmaß", "Auf jeder Seite rechts die 200-mm-Strecke mit dem Lineal prüfen. Misst sie nicht genau 200 mm, den Drucker auf 100 % stellen."),
        ("Zusammenlegen", "Jede Kachel zuerst an der grauen gestrichelten Trimmlinie auf 184 × 256 mm beschneiden. Dann so übereinanderlegen, dass die grünen Passkreuze (Kreuz mit Kreis) der Nachbarseiten deckungsgleich liegen. Die Kacheln überlappen 16 mm."),
        ("Verbinden", "Von links nach rechts, dann von oben nach unten zusammenkleben. Anschluss und Nummer der Nachbarkacheln stehen in der Fußzeile jeder Seite."),
        ("Prüfen", "Die durchgehenden Linien der Rahmen und der Maße kontrollieren; die Kacheln nennen dieselben Maße wie die Vorlage."),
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
    notes = [
        ("RAHMEN", [
            "A hinten: 400 × 865 mm · Holm 825 mm · Neigung 21,8° (Säge 22°)",
            "B vorn: 484 × 823 mm · Holm 783 mm · Neigung 24,3° (Säge 24°)",
        ]),
        ("STELLUNG", [
            "Auflagen: hinten 800 mm (Oberkante A) · vorn 710 mm (Klötze 40 × 40) · 320 mm auseinander",
            "Brettauflage 15,7° · Öffnung ≈ 46° · Kreuzung/Bolzen 353 mm über Boden · Kette begrenzt die Öffnung",
            "Stellmaß 484 × 369 × 803 mm (B × T × H) · Fußspannweite außen 319 mm (167 + 152), Fußmitten 300 mm",
            "Untere Riegel: A UK 136 mm ab Fuß (120 mm über Boden) · B UK 80 mm ab Fuß",
        ]),
        ("BOHREN / BESCHLÄGE", [
            "2 × M8-Gewindestange 110 mm · Loch Ø 8,5 waagerecht durch 40 + 2 + 40 = 82 mm Holz",
            "2 mm Spalt mit Kunststoffscheibe 17 × 8,4 · außen Scheiben 25 × 8,4 + Stoppmuttern",
        ]),
        ("UMRECHNUNG / ACHTUNG", [
            "Flachmaß = 353 / cos(Neigung) ab Mitte Fußgehrung: A 381 mm · B 386 mm",
            "Achtung: rote 60-mm-Kreuzungszone der Rahmenzeichnungen (Mitte 384 / 399) ist das Modell ohne Fußgehrung",
            "und mit 18-mm-Klotzversatz bei B – nicht als Bohrmittel für B verwenden.",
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
        f'Erzeugt mit tools/make_aufriss.py · Vorlage: tmp/hackbrettstaender-seite.svg · 1:1 (1 mm auf dem Papier = 1 mm am Werkstück)</text>'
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
        '#set document(title: "Hackbrettständer – Aufriss 1:1 (A4-Kacheln)")',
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
