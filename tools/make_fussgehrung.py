#!/usr/bin/env python3
"""Zeichnet die Fußgehrung des Holms als bemaßte Schnittfigur.

Seitenansicht des Holmendes: 18 mm dick, links auf Rahmenneigung
angeschrägt. Der Schnitt nimmt der Länge nach vorn 8 mm, hinten 7 mm weg;
die dabei entstehende Auflagefläche ist rund 20 mm tief.

    python3 tools/make_fussgehrung.py docs/fussgehrung.png
"""
from __future__ import annotations

import math
import sys

from PIL import Image, ImageDraw, ImageFont

BLACK = (25, 25, 25)
GREY = (140, 140, 140)
FILL = (233, 233, 233)

T = 18.0   # Dicke in der Zeichenebene
R = 8.0    # weggenommene Länge (vorn; hinten 7)
L = 55.0   # gezeichnete Bauteillänge (schematisch)

ML, MR, MT, MB = 34, 40, 24, 16   # Ränder in mm
PX = 20.0                          # Pixel je mm (Zeichenmaßstab)
SS = 2                             # Übertragung für weiche Kanten


def load_font(size_mm: float, bold: bool = False) -> ImageFont.FreeTypeFont:
    name = "Arial Bold.ttf" if bold else "Arial.ttf"
    return ImageFont.truetype(f"/System/Library/Fonts/Supplemental/{name}", int(size_mm * PX * SS))


def make(path: str) -> None:
    w_mm, h_mm = ML + L + MR, MT + T + MB
    img = Image.new("RGB", (int(w_mm * PX * SS), int(h_mm * PX * SS)), "white")
    d = ImageDraw.Draw(img)
    font = load_font(4.0)
    fontb = load_font(4.2, bold=True)

    def px(p):
        return (p[0] * PX * SS, p[1] * PX * SS)

    def line(p, q, fill=BLACK, w=0.35):
        d.line([px(p), px(q)], fill=fill, width=max(1, round(w * PX * SS)))

    def dash(p, q, fill=GREY, w=0.30, on=2.6, off=2.0):
        dx, dy = q[0] - p[0], q[1] - p[1]
        length = math.hypot(dx, dy)
        ux, uy = dx / length, dy / length
        s = 0.0
        while s < length:
            e = min(s + on, length)
            line((p[0] + ux * s, p[1] + uy * s), (p[0] + ux * e, p[1] + uy * e), fill, w)
            s = e + off

    def arrow(tip, tail, fill=BLACK, size=2.8):
        dx, dy = tip[0] - tail[0], tip[1] - tail[1]
        length = math.hypot(dx, dy)
        ux, uy = dx / length, dy / length
        bx, by = tip[0] - ux * size, tip[1] - uy * size
        ox, oy = -uy * size * 0.42, ux * size * 0.42
        d.polygon([px(tip), px((bx + ox, by + oy)), px((bx - ox, by - oy))], fill=fill)

    def dim(p, q, fill=BLACK):
        line(p, q, fill, 0.30)
        arrow(p, q, fill)
        arrow(q, p, fill)

    def text(xy, s, f=font, fill=BLACK, anchor="lm"):
        d.text(px(xy), s, font=f, fill=fill, anchor=anchor)

    bx, by = ML, MT          # linke obere Ecke des Rohlings
    A = (bx + R, by)         # nach dem Schnitt oben
    B = (bx + L, by)         # oben rechts
    C = (bx + L, by + T)     # unten rechts
    D = (bx, by + T)         # unten links (Ecke vor dem Schnitt)

    # Bauteil mit angeschrägtem Ende
    d.polygon([px(A), px(B), px(C), px(D)], fill=FILL, outline=BLACK, width=max(1, round(0.55 * PX * SS)))
    # ursprüngliche Stirnfläche (vor dem Schnitt)
    dash((bx, by), D)

    # die Schnittfläche (Auflage) etwas kräftiger
    line(D, A, BLACK, 0.85)

    # Dicke 18 mm
    xd = bx + L + 14
    line((bx + L, by), (bx + L + 18, by), GREY, 0.25)
    line((bx + L, by + T), (bx + L + 18, by + T), GREY, 0.25)
    dim((xd, by), (xd, by + T))
    text((xd + 3, by + T / 2), "18 mm", anchor="lm")

    # weggenommene Länge 8 / 7 mm
    yd = by - 12
    line((bx, by), (bx, by - 14), GREY, 0.25)
    line((A[0], by), (A[0], by - 14), GREY, 0.25)
    dim((bx, yd), (A[0], yd))
    text(((bx + A[0]) / 2, by - 16), "vorn 8 / hinten 7 mm", anchor="ms")

    # Winkel zwischen alter Stirnfläche und Schnitt
    cx, cy = D
    rad = 8.5
    bbox = [px((cx - rad, cy - rad)), px((cx + rad, cy + rad))]
    d.arc(bbox, start=270, end=270 + math.degrees(math.atan2(R, T)), fill=BLACK, width=max(1, round(0.3 * PX * SS)))
    text((cx, D[1] + 7), "vorn 24,3° / hinten 21,8°", anchor="lm")

    # Auflagefläche (Schnittfläche) mit Ziehpfeil
    m = ((D[0] + A[0]) / 2, (D[1] + A[1]) / 2)
    tx, ty = bx + R + 6, by + T / 2
    line((tx - 1, ty), m, BLACK, 0.3)
    arrow(m, (tx - 1, ty), BLACK, 2.4)
    text((tx + 1.5, ty), "Auflage ≈ 20 mm", anchor="lm")

    img = img.resize((img.width // SS, img.height // SS), Image.LANCZOS)
    img.save(path)
    print(f"{path}: {img.width}×{img.height}")


if __name__ == "__main__":
    make(sys.argv[1] if len(sys.argv) > 1 else "docs/fussgehrung.png")
