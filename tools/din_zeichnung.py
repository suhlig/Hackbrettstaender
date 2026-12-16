#!/usr/bin/env python3
"""DIN-gerechte technische Zeichnungen als SVG (DIN 919-1 / DIN EN ISO 128).

Die Zeichnungen dieses Projekts sind für die Holzverarbeitung gedacht; die
passende Norm ist DIN 919-1 (Technische Zeichnungen – Holzverarbeitung –
Grundlagen). Sie verweist für Linien und Schrift auf DIN EN ISO 128 bzw.
DIN EN ISO 3098 und regelt die Bemaßung für Holzarbeiten:

* sichtbare Kanten: breite Volllinie (hier 0,5 mm, Liniengruppe 0,5)
* verdeckte Kanten: schmale Strichlinie
* Mittellinien: schmale Strichpunktlinie; Mittellinienkreuz als feine Volllinie
* Maß-, Maßhilfs- und Hinweislinien: schmale Volllinie
* Maßlinienbegrenzung als 45°-Schrägstrich (Maßpfeile nur für Radien/Durchmesser)
* Maßzahlen über der Maßlinie, waagerecht oder von rechts lesbar, Maße in mm
* Maßhilfslinien etwa 2 mm von der Kante abgesetzt, Maßlinien etwa 10 mm
  von der Körperkante entfernt, parallele Maßlinien etwa 8 mm auseinander
* Schriftfeld unten rechts (DIN EN ISO 7200)

Alle Maße in Papier-Millimetern; der Maßstab wird im Zeichner auf die
Modellkoordinaten angewendet.
"""
from __future__ import annotations

import math
from xml.sax.saxutils import escape

# Liniengruppe 0,5 (DIN EN ISO 128-2): breit 0,5 mm, schmal 0,25 mm.
THICK = 0.5
THIN = 0.25
INK = "#000000"
FONT = "IBM Plex Sans, DejaVu Sans, Arial, sans-serif"

H_DIM = 3.5      # Maßzahlen (ISO 3098, Schrifthöhe 3,5 mm)
H_NOTE = 2.5     # Hinweise und Schriftfeld-Beschriftung
H_SUB = 3.5
H_TITLE = 5.0

DASH_HIDDEN = "2 0.8"          # schmale Strichlinie, verdeckte Kanten
DASH_CENTER = "8 1 1 1"        # schmale Strichpunktlinie, Mittellinie
DASH_ADJACENT = "8 1 1 1 1 1"  # Strich-Zweipunktlinie, angrenzende Teile

BORDER = 4.0


class DinSheet:
    """Ein SVG-Blatt in Papier-Millimetern."""

    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height
        self.items: list[str] = []

    # -- Grundformen ------------------------------------------------------
    def line(self, p1, p2, width: float = THIN, dash: str | None = None) -> None:
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(
            f'<line x1="{p1[0]:.3f}" y1="{p1[1]:.3f}" x2="{p2[0]:.3f}" y2="{p2[1]:.3f}" '
            f'stroke="{INK}" stroke-width="{width:.3f}"{dash_attr} stroke-linecap="butt"/>'
        )

    def polyline(self, pts, width: float = THICK, dash: str | None = None,
                 close: bool = False) -> None:
        if not pts:
            return
        points = list(pts)
        if close:
            points = points + [points[0]]
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        s = " ".join(f"{p[0]:.3f},{p[1]:.3f}" for p in points)
        self.items.append(
            f'<polyline points="{s}" fill="none" stroke="{INK}" '
            f'stroke-width="{width:.3f}"{dash_attr} stroke-linejoin="miter" '
            f'stroke-linecap="butt"/>'
        )

    def polygon(self, pts, fill: str = "#ffffff", width: float = THICK,
                dash: str | None = None) -> None:
        if not pts:
            return
        s = " ".join(f"{p[0]:.3f},{p[1]:.3f}" for p in pts)
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(
            f'<polygon points="{s}" fill="{fill}" stroke="{INK}" '
            f'stroke-width="{width:.3f}"{dash_attr} stroke-linejoin="miter"/>'
        )

    def rect(self, x1: float, y1: float, x2: float, y2: float,
             fill: str = "#ffffff", width: float = THICK,
             dash: str | None = None) -> None:
        pts = [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]
        self.polygon(pts, fill=fill, width=width, dash=dash)

    def circle(self, center, radius: float, width: float = THIN,
               dash: str | None = None, fill: str = "none") -> None:
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(
            f'<circle cx="{center[0]:.3f}" cy="{center[1]:.3f}" r="{radius:.3f}" '
            f'fill="{fill}" stroke="{INK}" stroke-width="{width:.3f}"{dash_attr}/>'
        )

    def dot(self, p, radius: float = 0.4) -> None:
        self.items.append(
            f'<circle cx="{p[0]:.3f}" cy="{p[1]:.3f}" r="{radius:.3f}" fill="{INK}"/>'
        )

    def text(self, x: float, y: float, value: str, h: float = H_DIM,
             anchor: str = "middle", weight: str = "normal",
             rotate: float | None = None, baseline: str = "alphabetic") -> None:
        transform = (
            f' transform="rotate({rotate:.2f} {x:.3f} {y:.3f})"'
            if rotate is not None
            else ""
        )
        self.items.append(
            f'<text x="{x:.3f}" y="{y:.3f}" font-family="{FONT}" '
            f'font-size="{h:.3f}" font-weight="{weight}" fill="{INK}" '
            f'text-anchor="{anchor}" dominant-baseline="{baseline}"{transform}>'
            f"{escape(value)}</text>"
        )

    # -- Bemaßung nach DIN 919 / DIN 406 --------------------------------
    def slash(self, p, angle_deg: float = -45.0, length: float = 3.6) -> None:
        a = math.radians(angle_deg)
        half = length / 2.0
        dx, dy = half * math.cos(a), half * math.sin(a)
        self.line((p[0] - dx, p[1] - dy), (p[0] + dx, p[1] + dy), width=THICK)

    def arrow_head(self, tip, angle_deg: float, length: float = 2.8,
                   half: float = 0.55) -> None:
        a = math.radians(angle_deg)
        ux, uy = math.cos(a), math.sin(a)
        nx, ny = -uy, ux
        bx, by = tip[0] - length * ux, tip[1] - length * uy
        pts = [
            tip,
            (bx + half * nx, by + half * ny),
            (bx - half * nx, by - half * ny),
        ]
        s = " ".join(f"{x:.3f},{y:.3f}" for x, y in pts)
        self.items.append(
            f'<polygon points="{s}" fill="{INK}" stroke="{INK}" stroke-width="0.2"/>'
        )

    def _extension(self, p, q, gap: float = 2.0, over: float = 2.0) -> None:
        """Maßhilfslinie von Punkt p in Richtung q, 2 mm abgesetzt, 2 mm Überstand."""
        dx, dy = q[0] - p[0], q[1] - p[1]
        length = math.hypot(dx, dy)
        if length < 1e-9:
            return
        ux, uy = dx / length, dy / length
        start = (p[0] + ux * gap, p[1] + uy * gap)
        end = (q[0] + ux * over, q[1] + uy * over)
        if (q[0] - p[0]) * ux + (q[1] - p[1]) * uy < 0:
            start, end = p, q
        self.line(start, end, width=THIN)

    def dim_h(self, p1, p2, y_dim: float, label: str, h: float = H_DIM) -> None:
        """Waagerechtes Maß zwischen p1.x und p2.x auf Höhe y_dim."""
        for p in (p1, p2):
            if abs(p[1] - y_dim) > 0.1:
                q = (p[0], y_dim)
                dx, dy = q[0] - p[0], q[1] - p[1]
                length = math.hypot(dx, dy)
                ux, uy = dx / length, dy / length
                self.line((p[0] + ux * 2.0, p[1] + uy * 2.0),
                          (q[0] + ux * 2.0, q[1] + uy * 2.0), width=THIN)
        x1, x2 = p1[0], p2[0]
        if x1 > x2:
            x1, x2 = x2, x1
        self.line((x1, y_dim), (x2, y_dim), width=THIN)
        self.slash((x1, y_dim))
        self.slash((x2, y_dim))
        self.text((x1 + x2) / 2, y_dim - 1.0, label, h=h)

    def dim_v(self, p1, p2, x_dim: float, label: str, h: float = H_DIM) -> None:
        """Senkrechtes Maß zwischen p1.y und p2.y auf Höhe x_dim."""
        for p in (p1, p2):
            if abs(p[0] - x_dim) > 0.1:
                q = (x_dim, p[1])
                dx, dy = q[0] - p[0], q[1] - p[1]
                length = math.hypot(dx, dy)
                ux, uy = dx / length, dy / length
                self.line((p[0] + ux * 2.0, p[1] + uy * 2.0),
                          (q[0] + ux * 2.0, q[1] + uy * 2.0), width=THIN)
        y1, y2 = p1[1], p2[1]
        if y1 > y2:
            y1, y2 = y2, y1
        self.line((x_dim, y1), (x_dim, y2), width=THIN)
        self.slash((x_dim, y1))
        self.slash((x_dim, y2))
        self.text(x_dim - 1.0, (y1 + y2) / 2, label, h=h, rotate=-90,
                  baseline="alphabetic")

    def dim_chain_h(self, points, y_dim: float, labels: list[str],
                    h: float = H_DIM) -> None:
        for p in points:
            if abs(p[1] - y_dim) > 0.1:
                q = (p[0], y_dim)
                dx, dy = q[0] - p[0], q[1] - p[1]
                length = math.hypot(dx, dy)
                ux, uy = dx / length, dy / length
                self.line((p[0] + ux * 2.0, p[1] + uy * 2.0),
                          (q[0] + ux * 2.0, q[1] + uy * 2.0), width=THIN)
        xs = [p[0] for p in points]
        self.line((xs[0], y_dim), (xs[-1], y_dim), width=THIN)
        for x in xs:
            self.slash((x, y_dim))
        for a, b, label in zip(xs, xs[1:], labels):
            self.text((a + b) / 2, y_dim - 1.0, label, h=h)

    def dim_chain_v(self, points, x_dim: float, labels: list[str],
                    h: float = H_DIM) -> None:
        for p in points:
            if abs(p[0] - x_dim) > 0.1:
                q = (x_dim, p[1])
                dx, dy = q[0] - p[0], q[1] - p[1]
                length = math.hypot(dx, dy)
                ux, uy = dx / length, dy / length
                self.line((p[0] + ux * 2.0, p[1] + uy * 2.0),
                          (q[0] + ux * 2.0, q[1] + uy * 2.0), width=THIN)
        ys = sorted((p[1] for p in points), reverse=True)
        self.line((x_dim, ys[0]), (x_dim, ys[-1]), width=THIN)
        for y in ys:
            self.slash((x_dim, y))
        for a, b, label in zip(ys, ys[1:], labels):
            self.text(x_dim - 1.0, (a + b) / 2, label, h=h, rotate=-90)

    def dim_aligned(self, p1, p2, offset: float, label: str,
                    h: float = H_DIM, note: str | None = None) -> None:
        """Ausgerichtetes Maß parallel zu p1-p2, um offset mm versetzt.

        Positives offset liegt links der Richtung p1 -> p2 (in Papierkoordinaten).
        """
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        length = math.hypot(dx, dy)
        if length < 1e-9:
            return
        ux, uy = dx / length, dy / length
        nx, ny = uy, -ux
        sign = 1.0 if offset >= 0 else -1.0
        q1 = (p1[0] + nx * offset, p1[1] + ny * offset)
        q2 = (p2[0] + nx * offset, p2[1] + ny * offset)
        for p, q in ((p1, q1), (p2, q2)):
            self.line((p[0] + nx * sign * 2.0, p[1] + ny * sign * 2.0),
                      (q[0] + nx * sign * 2.0, q[1] + ny * sign * 2.0), width=THIN)
        self.line(q1, q2, width=THIN)
        base_angle = math.degrees(math.atan2(dy, dx))
        self.slash(q1, angle_deg=base_angle - 45.0)
        self.slash(q2, angle_deg=base_angle - 45.0)

        angle = base_angle
        if angle > 90.0:
            angle -= 180.0
        elif angle <= -90.0:
            angle += 180.0
        a = math.radians(angle)
        tx, ty = math.cos(a), math.sin(a)
        nx_t, ny_t = ty, -tx
        mid = ((q1[0] + q2[0]) / 2 + nx_t * 1.0,
               (q1[1] + q2[1]) / 2 + ny_t * 1.0)
        self.text(mid[0], mid[1], label, h=h, rotate=angle)
        if note:
            mid2 = ((q1[0] + q2[0]) / 2 - nx_t * 2.6,
                    (q1[1] + q2[1]) / 2 - ny_t * 2.6)
            self.text(mid2[0], mid2[1], note, h=H_NOTE, rotate=angle)

    # -- Hinweislinien und Schriftfeld ------------------------------------
    def leader(self, target, pos, text_value: str, h: float = H_NOTE,
               anchor: str = "start", dot: bool = True) -> None:
        self.line(target, pos, width=THIN)
        if dot:
            self.dot(target, radius=0.35)
        dy = 0.0
        if anchor == "start":
            dy = 0.8
        self.text(pos[0], pos[1] + dy, text_value, h=h, anchor=anchor)

    def sheet_border(self, margin: float = BORDER) -> None:
        self.rect(margin, margin, self.width - margin, self.height - margin,
                  fill="none", width=THICK)

    def title_block(self, x: float, y: float, w: float, h: float,
                    title: str, number: str, scale: str, material: str,
                    sheet: str = "1/1") -> None:
        """Schriftfeld nach DIN EN ISO 7200 (kompakte Ausführung)."""
        self.rect(x, y, x + w, y + h, fill="#ffffff", width=THICK)
        row1 = y + 8.5
        row2 = y + (h + 8.5) / 2
        self.line((x, row1), (x + w, row1), width=THIN)
        self.line((x, row2), (x + w, row2), width=THIN)
        xr = x + w * 0.60
        self.line((xr, row1), (xr, y + h), width=THIN)

        self.text(x + 1.4, y + 2.6, "Benennung", h=1.8, anchor="start")
        self.text(x + 1.4, y + 7.0, title, h=H_SUB, anchor="start", weight="bold")

        self.text(x + 1.4, row1 + 2.6, "Zeichnungsnummer", h=1.8, anchor="start")
        self.text(x + 1.4, row1 + 6.2, number, h=H_DIM, anchor="start")
        self.text(xr + 1.4, row1 + 2.6, "Maßstab", h=1.8, anchor="start")
        self.text(xr + 1.4, row1 + 6.2, scale, h=H_DIM, anchor="start")

        self.text(x + 1.4, row2 + 2.6, "Werkstoff", h=1.8, anchor="start")
        self.text(x + 1.4, row2 + 6.2, material, h=H_NOTE, anchor="start")
        self.text(xr + 1.4, row2 + 2.6, "Blatt", h=1.8, anchor="start")
        self.text(xr + 1.4, row2 + 6.2, sheet, h=H_DIM, anchor="start")

    def save(self, path) -> None:
        body = "\n  ".join(self.items)
        svg = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{self.width:.2f}mm" height="{self.height:.2f}mm" '
            f'viewBox="0 0 {self.width:.2f} {self.height:.2f}">\n'
            f'  <rect x="0" y="0" width="{self.width:.2f}" '
            f'height="{self.height:.2f}" fill="#ffffff"/>\n'
            f"  {body}\n"
            "</svg>\n"
        )
        path.write_text(svg, encoding="utf-8")
