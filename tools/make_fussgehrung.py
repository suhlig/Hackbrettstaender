#!/usr/bin/env python3
"""Zeichnet das Holmende isometrisch mit der Fußgehrung.

Das Brett liegt flach (Dicke aus tools/build_model.py nach oben); an der Stirnseite ist die
Gehrung geschnitten. Die Seitenfläche mit dem Schnitt ist verzerrungsfrei
gezeichnet, damit der Winkel im Bild stimmt. Angegeben wird nur der Winkel,
um den das Sägeblatt geneigt wird – die Länge kommt aus dem Zuschnitt.

    python3 tools/make_fussgehrung.py docs/fussgehrung.png
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from build_model import MATERIAL_BREITE, MATERIAL_STAERKE, massdaten

BLACK = (25, 25, 25)
GREY = (150, 150, 150)
TOP = (200, 200, 200)
CUT = (250, 250, 250)
SIDE = (224, 224, 224)

MASSE = massdaten()
W = MATERIAL_BREITE         # Breite
T = MATERIAL_STAERKE        # Dicke (nach oben)
L = 52.0                    # gezeigte Länge
SAEGEWINKEL = int(MASSE["saege_b"])
THETA = math.radians(SAEGEWINKEL)   # dargestellter Sägeblattwinkel (vorn)
H = T * math.tan(THETA)      # am oberen Rand weggeschnittene Länge

PX = 20.0    # Pixel je mm (Zeichenmaßstab)
SS = 2       # Übertragung für weiche Kanten


FONT_DIRS = [
    Path.home() / "Library/Fonts",  # macOS, nur für diesen Benutzer
    Path("/Library/Fonts"),  # macOS, für alle Benutzer
    Path("/System/Library/Fonts"),
    Path.home() / ".local/share/fonts",  # Linux, nur für diesen Benutzer
    Path.home() / ".fonts",
    Path("/usr/share/fonts/truetype/ibm-plex"),  # Debian/Ubuntu: fonts-ibm-plex
    Path("/usr/share/fonts/opentype/ibm-plex"),
]


def load_font(size_mm: float, bold: bool = False) -> ImageFont.FreeTypeFont:
    name = "IBMPlexSans-Bold" if bold else "IBMPlexSans-Regular"
    candidates = [
        directory / (name + suffix) for directory in FONT_DIRS for suffix in (".otf", ".ttf")
    ]
    # Arial liegt auf jedem macOS und hält als Ersatz her, wenn IBM Plex fehlt
    candidates.append(
        Path("/System/Library/Fonts/Supplemental") / ("Arial Bold.ttf" if bold else "Arial.ttf")
    )
    for path in candidates:
        if path.exists():
            return ImageFont.truetype(str(path), int(size_mm * PX * SS))
    raise FileNotFoundError(name)


def proj(p) -> tuple[float, float]:
    # Länge waagerecht, Dicke senkrecht, Breite schräg nach hinten oben.
    x, y, z = p
    return (y + 0.5 * x, -(z + 0.35 * x))


def make(path: str) -> None:
    pts = [proj((x, y, z)) for x in (0.0, W) for y in (0.0, L) for z in (0.0, T)]
    minx, maxx = min(p[0] for p in pts), max(p[0] for p in pts)
    miny, maxy = min(p[1] for p in pts), max(p[1] for p in pts)
    pad_l, pad_r, pad_t, pad_b = 12.0, 12.0, 14.0, 12.0
    w_mm, h_mm = (maxx - minx) + pad_l + pad_r, (maxy - miny) + pad_t + pad_b

    img = Image.new("RGB", (int(w_mm * PX * SS), int(h_mm * PX * SS)), "white")
    d = ImageDraw.Draw(img)
    font = load_font(3.2)
    font_bold = load_font(3.4, bold=True)

    def P3(p):
        q = proj(p)
        return ((q[0] - minx + pad_l) * PX * SS, (q[1] - miny + pad_t) * PX * SS)

    def P2(p):
        return ((p[0] - minx + pad_l) * PX * SS, (p[1] - miny + pad_t) * PX * SS)

    def wmm(v):
        return max(1, round(v * PX * SS))

    def line(a, b, fill=BLACK, w=0.35):
        d.line([P3(a), P3(b)], fill=fill, width=wmm(w))

    def line2(a, b, fill=GREY, w=0.25):
        d.line([P2(a), P2(b)], fill=fill, width=wmm(w))

    def dash(a, b, fill=GREY, w=0.30, on=2.4, off=1.8):
        pa, pb = P3(a), P3(b)
        dx, dy = pb[0] - pa[0], pb[1] - pa[1]
        length = math.hypot(dx, dy)
        ux, uy = dx / length, dy / length
        s = 0.0
        while s < length:
            e = min(s + on * PX * SS, length)
            d.line([(pa[0] + ux * s, pa[1] + uy * s), (pa[0] + ux * e, pa[1] + uy * e)],
                   fill=fill, width=wmm(w))
            s = e + off * PX * SS

    def poly(points, fill, outline=BLACK, w=0.40):
        d.polygon([P3(p) for p in points], fill=fill)
        closed = list(points) + [points[0]]
        for a, b in zip(closed, closed[1:]):
            line(a, b, outline, w)

    def text(p2, s, f=font):
        d.text(P2(p2), s, font=f, fill=BLACK, anchor="mm")

    # Eckpunkte: y = Länge, z = Dicke, x = Breite
    A, B = (0.0, 0.0, 0.0), (W, 0.0, 0.0)        # vorn unten
    C, D = (W, L, 0.0), (0.0, L, 0.0)            # hinten unten
    A2, B2 = (0.0, H, T), (W, H, T)              # Schnitt oben
    C2, D2 = (W, L, T), (0.0, L, T)              # hinten oben
    At = (0.0, 0.0, T)                     # alte Stirnfläche oben

    # Flächen: Oberseite, Schnittfläche (links), Seite x=0 (verzerrungsfrei)
    poly([A2, B2, C2, D2], TOP)
    poly([A, B, B2, A2], CUT, w=0.70)
    poly([A, D, D2, A2], SIDE, w=0.85)

    # alte Stirnfläche (vor dem Schnitt) als senkrechte Bezugslinie
    dash(A, At)

    # Winkel am Punkt A: zwischen alter Stirnfläche (senkrecht) und Schnitt
    arc = []
    for i in range(17):
        phi = THETA * i / 16
        arc.append((0.0, 15.0 * math.sin(phi), 15.0 * math.cos(phi)))
    for a, b in zip(arc, arc[1:]):
        line(a, b, BLACK, 0.35)

    # Winkelwert am Bogen, mit kurzer Führungslinie in den freien Keil
    text((0.0, -24.0), f"{SAEGEWINKEL}°", font_bold)
    line2((0.0, -21.8), (3.16, -14.66))

    img = img.resize((img.width // SS, img.height // SS), Image.LANCZOS)
    img.save(path)
    print(f"{path}: {img.width}×{img.height}")


if __name__ == "__main__":
    make(sys.argv[1] if len(sys.argv) > 1 else "docs/fussgehrung.png")
