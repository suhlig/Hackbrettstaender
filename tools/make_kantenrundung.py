#!/usr/bin/env python3
"""Zeichnet die Kantenrundung R3 nach dem Verleimen und die Abklebzonen.

Links: die Ecke eines verleimten Rahmens. 12 mm beiderseits der Fuge werden
abgeklebt und bleiben scharf; die Längskanten davor und danach werden mit R3
gerundet.

Rechts: der Innenwinkel der Rahmenöffnung. Der Fräser erreicht nicht den
letzten Winkel; dort wird mit Feile und 180er Schleifpapier nachgearbeitet.

    python3 tools/make_kantenrundung.py docs/kantenrundung.png
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

INK = (25, 25, 25)
GREY = (120, 120, 120)
WOOD = (232, 205, 182)
WOOD_ROUND = (203, 170, 143)
ACCENT = (178, 58, 43)
WHITE = (255, 255, 255)

W, H = 1800, 800
SS = 2

FONT_DIRS = [
    Path.home() / "Library/Fonts",
    Path("/Library/Fonts"),
    Path("/System/Library/Fonts"),
    Path("/System/Library/Fonts/Supplemental"),
    Path("/usr/share/fonts/truetype/ibm-plex"),
    Path("/usr/share/fonts/opentype/ibm-plex"),
]


def load_font(px: float, bold: bool = False) -> ImageFont.FreeTypeFont:
    name = "IBMPlexSans-Bold" if bold else "IBMPlexSans-Regular"
    candidates = [
        directory / (name + suffix)
        for directory in FONT_DIRS
        for suffix in (".otf", ".ttf")
    ]
    candidates.append(
        Path("/System/Library/Fonts/Supplemental")
        / ("Arial Bold.ttf" if bold else "Arial.ttf")
    )
    for path in candidates:
        if path.exists():
            return ImageFont.truetype(str(path), int(px * SS))
    raise FileNotFoundError(name)


def main(path: str) -> None:
    img = Image.new("RGB", (W * SS, H * SS), WHITE)
    d = ImageDraw.Draw(img)
    f_title = load_font(30, True)
    f_sub = load_font(21, True)
    f_body = load_font(18)
    f_small = load_font(15)
    f_tiny = load_font(13)

    def text(xy, s, font=f_body, fill=INK, anchor="la"):
        d.text((xy[0] * SS, xy[1] * SS), s, font=font, fill=fill, anchor=anchor)

    def line(p0, p1, fill=INK, width=2.0):
        d.line(
            [(p0[0] * SS, p0[1] * SS), (p1[0] * SS, p1[1] * SS)],
            fill=fill,
            width=max(1, int(width * SS)),
        )

    def dashed_line(p0, p1, fill=GREY, width=1.5, dash=(8, 6)):
        x0, y0 = p0
        x1, y1 = p1
        dist = math.hypot(x1 - x0, y1 - y0)
        if dist == 0:
            return
        ux, uy = (x1 - x0) / dist, (y1 - y0) / dist
        a = 0.0
        while a < dist:
            b = min(dist, a + dash[0])
            line((x0 + ux * a, y0 + uy * a), (x0 + ux * b, y0 + uy * b),
                 fill, width)
            a += dash[0] + dash[1]

    def poly(pts, fill=None, outline=INK, width=2.0):
        pp = [(p[0] * SS, p[1] * SS) for p in pts]
        if fill is not None:
            d.polygon(pp, fill=fill)
        if outline is not None:
            d.line(pp + [pp[0]], fill=outline, width=max(1, int(width * SS)),
                   joint="curve")

    def arrow(x, y, angle_deg, size=7.0, fill=INK):
        a = math.radians(angle_deg)
        for off in (-0.42, 0.42):
            d.polygon(
                [(x * SS, y * SS),
                 ((x + size * math.cos(a + off)) * SS,
                  (y + size * math.sin(a + off)) * SS)],
                fill=fill,
            )

    def taper_w(t: float, r: float) -> float:
        t = max(0.0, min(1.0, t))
        t = t * t * (3 - 2 * t)
        return r * t

    text((W / 2, 34), "Kantenrundung R3 nach dem Verleimen – was scharf bleibt",
         f_title, anchor="mm")

    s = 3.4
    R = 3.0
    SHARP = 12.0
    TAPER = 12.0

    # ============================================================ linkes Bild
    lx0, ly0 = 78, 90
    text((lx0, ly0), "Nach dem Verleimen – Ecke mit Stoßfuge", f_sub)
    text((lx0, ly0 + 26),
         "12 mm beiderseits der Fuge abkleben; die Längskanten laufen mit R3 durch.",
         f_body, fill=GREY)

    ox, oy = 210.0, 392.0
    B = 40.0
    HOLM = 80.0
    TRAV = 150.0

    def LX(mm):
        return ox + mm * s

    def LY(mm):
        return oy - mm * s

    # Flächen
    poly([(LX(0), LY(-HOLM)), (LX(B), LY(-HOLM)), (LX(B), LY(0)), (LX(0), LY(0))],
         fill=WOOD, outline=None)
    poly([(LX(0), LY(0)), (LX(TRAV), LY(0)), (LX(TRAV), LY(B)), (LX(0), LY(B))],
         fill=WOOD, outline=None)

    # Holm-Bänder: unten gerundet, oben 12 mm scharf
    ys = [-HOLM + (HOLM - SHARP) * i / 60 for i in range(61)]
    for x_outer, sign in ((0.0, 1.0), (B, -1.0)):
        inner = []
        for y in ys:
            if y <= -SHARP - TAPER:
                w = R
            elif y < -SHARP:
                w = taper_w((-SHARP - y) / TAPER, R)
            else:
                w = 0.0
            inner.append((x_outer + sign * w, y))
        poly([(LX(x_outer), LY(-HOLM)), (LX(x_outer), LY(-SHARP))]
             + [(LX(x), LY(y)) for x, y in reversed(inner)],
             fill=WOOD_ROUND, outline=None)

    # Traverse-Bänder: unten rechts der Fuge, oben ganz
    xs = [B + SHARP + (TRAV - (B + SHARP)) * i / 60 for i in range(61)]
    inner = []
    for x in xs:
        if x >= B + SHARP + TAPER:
            w = R
        elif x > B + SHARP:
            w = taper_w((x - (B + SHARP)) / TAPER, R)
        else:
            w = 0.0
        inner.append((x, w))
    poly([(LX(x), LY(0)) for x, _ in inner]
         + [(LX(x), LY(w)) for x, w in reversed(inner)],
         fill=WOOD_ROUND, outline=None)
    poly([(LX(0), LY(B)), (LX(TRAV), LY(B)), (LX(TRAV), LY(B - R)),
          (LX(0), LY(B - R))], fill=WOOD_ROUND, outline=None)

    # Umrisse
    poly([(LX(0), LY(-HOLM)), (LX(B), LY(-HOLM)), (LX(B), LY(0)), (LX(0), LY(0))],
         fill=None, outline=INK, width=2.2)
    poly([(LX(0), LY(0)), (LX(TRAV), LY(0)), (LX(TRAV), LY(B)), (LX(0), LY(B))],
         fill=None, outline=INK, width=2.2)

    # rote Zonen: abkleben / scharf lassen
    line((LX(0), LY(0)), (LX(0), LY(-SHARP)), ACCENT, 4.0)
    line((LX(B), LY(0)), (LX(B), LY(-SHARP)), ACCENT, 4.0)
    line((LX(0), LY(0)), (LX(B + SHARP), LY(0)), ACCENT, 4.0)

    # Maße 12
    xd = B + 9
    line((LX(B), LY(-SHARP)), (LX(xd + 4), LY(-SHARP)), GREY, 1.0)
    line((LX(B), LY(0)), (LX(xd + 4), LY(0)), GREY, 1.0)
    line((LX(xd), LY(-SHARP)), (LX(xd), LY(0)), INK, 1.3)
    arrow(LX(xd), LY(-SHARP), -90, 6.0)
    arrow(LX(xd), LY(0), 90, 6.0)
    text((LX(xd) + 8, (LY(-SHARP) + LY(0)) / 2), "12", f_small, anchor="lm")

    yd = -SHARP - 8
    line((LX(B), LY(0) + 6), (LX(B), LY(yd) + 9), GREY, 1.0)
    line((LX(B + SHARP), LY(0) + 6), (LX(B + SHARP), LY(yd) + 9), GREY, 1.0)
    line((LX(B), LY(yd)), (LX(B + SHARP), LY(yd)), INK, 1.3)
    arrow(LX(B), LY(yd), 0, 6.0)
    arrow(LX(B + SHARP), LY(yd), 180, 6.0)
    text((LX(B + SHARP / 2), LY(yd) + 16), "12", f_small, anchor="mm")

    # Beschriftungen
    text((LX(20), LY(-54)), "Holm", f_small, anchor="mm")
    text((LX(108), LY(20)), "Traverse", f_small, anchor="mm")
    text((LX(66), LY(9)), "Fuge", f_small)
    line((LX(63), LY(7)), (LX(24), LY(0.5)), INK, 1.0)

    text((LX(-34), LY(-58)), "R3", f_small)
    line((LX(-30), LY(-55)), (LX(2), LY(-62)), GREY, 1.0)
    text((LX(19), LY(-18)), "Auslauf", f_tiny, fill=GREY, anchor="mm")

    # =========================================================== rechtes Bild
    rx0, ry0 = 990, 90
    text((rx0, ry0), "Ecke nacharbeiten – Feile und Schleifpapier", f_sub)
    text((rx0, ry0 + 26),
         "In den Ecken erreicht der Fräser nicht den letzten Winkel.",
         f_body, fill=GREY)

    ox2, oy2 = 1160.0, 450.0
    s2 = 3.4
    BH = 40.0
    HR = 72.0

    def MX(mm):
        return ox2 + mm * s2

    def MY(mm):
        return oy2 - mm * s2

    # L-Ecke der Rahmenöffnung: Holm links unten, Traverse oben rechts
    # Material: x in [-BH, 0], y in [-100, 0] (Holm) und y in [0, BH], x in [-BH, 130] (Traverse)
    mat = [(-BH, -HR), (0, -HR), (0, 0), (130, 0), (130, BH), (-BH, BH)]
    poly([(MX(x), MY(y)) for x, y in mat], fill=WOOD, outline=None)

    # Rundungsbänder an der Öffnungskante (x=0 nach unten, y=0 nach rechts)
    # Holm rechte Kante
    poly([(MX(0), MY(-HR)), (MX(0), MY(-6)),
          (MX(-R), MY(-6)), (MX(-R), MY(-HR))],
         fill=WOOD_ROUND, outline=None)
    # Traverse untere Kante
    poly([(MX(6), MY(0)), (MX(130), MY(0)), (MX(130), MY(R)), (MX(6), MY(R))],
         fill=WOOD_ROUND, outline=None)
    # Holm linke Kante und Traverse obere Kante (schon gerundet)
    poly([(MX(-BH), MY(-HR)), (MX(-BH), MY(BH)), (MX(-BH + R), MY(BH)),
          (MX(-BH + R), MY(-HR))], fill=WOOD_ROUND, outline=None)
    poly([(MX(-BH), MY(BH)), (MX(130), MY(BH)), (MX(130), MY(BH - R)),
          (MX(-BH), MY(BH - R))], fill=WOOD_ROUND, outline=None)

    # Umriss
    poly([(MX(x), MY(y)) for x, y in mat], fill=None, outline=INK, width=2.2)

    # Ecke markieren
    ccx, ccy = MX(0), MY(0)
    rad = 13 * s2
    for a in range(0, 360, 12):
        a1 = math.radians(a)
        a2 = math.radians(a + 6)
        d.line([((ccx + rad * math.cos(a1)) * SS, (ccy + rad * math.sin(a1)) * SS),
                ((ccx + rad * math.cos(a2)) * SS, (ccy + rad * math.sin(a2)) * SS)],
               fill=GREY, width=int(1.6 * SS))

    text((MX(46), MY(-30)), "Hier mit der Feile", f_small)
    text((MX(46), MY(-38)), "und 180er Schleifpapier", f_small)
    text((MX(46), MY(-46)), "beiarbeiten.", f_small)
    line((MX(42), MY(-26)), (MX(3), MY(-4)), INK, 1.2)

    text((MX(-20), MY(-45)), "Holm", f_small, anchor="mm")
    text((MX(92), MY(20)), "Traverse", f_small, anchor="mm")
    text((MX(-28), MY(-22)), "R3", f_small)
    line((MX(-25), MY(-20)), (MX(-1.5), MY(-32)), GREY, 1.0)

    # ================================================================ Legende
    ly = H - 78
    line((90, ly), (126, ly), ACCENT, 4.0)
    text((134, ly), "abkleben und scharf lassen: 12 mm beiderseits jeder Stoßfuge, "
                   "60 mm um die Kreuzung, Fußgehrung nur entgraten", f_small,
         anchor="lm")
    d.rectangle([90 * SS, (ly + 22 - 9) * SS, 122 * SS, (ly + 22 + 9) * SS],
                fill=WOOD_ROUND)
    text((130, ly + 22), "R3 gerundet – nach dem Verleimen an allen übrigen "
                        "Längskanten", f_small, anchor="lm")

    text((W / 2, H - 24),
         "In den Ecken mit Feile und Schleifpapier nachhelfen; das ist "
         "Sichtarbeit, kein Maß.",
         f_body, fill=GREY, anchor="mm")

    img = img.resize((W, H), Image.LANCZOS)
    img.save(path)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "docs/kantenrundung.png")
