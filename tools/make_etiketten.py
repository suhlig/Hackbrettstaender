#!/usr/bin/env python3
"""Erzeugt die Werkstatt-Etiketten für den Rollendrucker.

BenchUp exportiert seine Werkstatt-Etiketten (Tools → Print Workshop Labels)
fest auf A4; eine Seitengröße lässt sich dort nicht einstellen. Der Thermoking
ist ein Zijiang ZJ-58 mit 58-mm-Rolle und kennt nur 57,86 mm Breite. Darum
entstehen die Etiketten hier: eine Seite je Bauteil, genau in der
Standard-Papiergröße des Druckers (57,86 × 64,21 mm), damit der Treiber
nichts skaliert.

Die Maße kommen aus denselben Kennzahlen wie Modell und Kundenunterlagen.
Geschrieben wird ``docs/etiketten-daten.typ``; das PDF baut Typst::

    python3 tools/make_etiketten.py
    typst compile docs/etiketten.typ docs/etiketten.pdf
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from build_model import (
    AUFLAGE_ABSTAND,
    AUFLAGE_HINTEN,
    AUFLAGE_VORN,
    KLOTZ,
    fussversatz,
    rahmen_kennzahlen,
)
from make_kundenunterlagen import frames, parts_for
from variante import ausgabe_docs

ROOT = Path(__file__).resolve().parent.parent
DATA = ausgabe_docs() / "etiketten-daten.typ"


def saegeblattwinkel(key: str) -> int:
    """Sägeblattneigung am Fußende, gerundet wie in der Bauanleitung.

    Die Neigung des Rahmens gegen die Senkrechte ist zugleich der Winkel, um
    den das Sägeblatt für die Fußgehrung geschwenkt wird: vorn 24°, hinten 22°.
    """
    e = fussversatz()
    if key == "A":
        theta, *_ = rahmen_kennzahlen(
            AUFLAGE_ABSTAND, AUFLAGE_HINTEN, -e, 0.0)
    else:
        theta, *_ = rahmen_kennzahlen(
            0.0, AUFLAGE_VORN, AUFLAGE_ABSTAND + e, KLOTZ)
    return round(abs(math.degrees(theta)))


def label(frame: dict, teil: str, laenge: str, querschnitt: str,
          hinweis: str, benchup: str) -> dict:
    rahmen = frame["titel"].replace(" (", " · ").replace(")", "")
    return {
        "kuerzel": frame["key"],
        "rahmen": rahmen,
        "teil": teil,
        "laenge": laenge,
        "querschnitt": querschnitt,
        "hinweis": hinweis,
        "benchup": benchup,
    }


def labels() -> list[dict]:
    """Ein Etikett je physischem Teil, in der Reihenfolge des Zusammenbaus."""
    out: list[dict] = []
    for frame in frames():
        key = frame["key"]
        winkel = saegeblattwinkel(key)
        for part in parts_for(frame):
            if part["teil"] == "Holm":
                for seite in ("links", "rechts"):
                    out.append(label(
                        frame, f"Holm {seite}", part["laenge"],
                        part["querschnitt"],
                        f"Fußgehrung, Sägeblatt {winkel}°",
                        f"{key} Holm {seite}",
                    ))
            elif part["teil"] == "Klotz":
                for seite in ("links", "rechts"):
                    out.append(label(
                        frame, f"Klotz {seite}", part["laenge"],
                        part["querschnitt"], "innen an den Holmen",
                        f"{key} Klotz {seite}",
                    ))
            elif part["teil"] == "Riegel unten":
                out.append(label(
                    frame, part["teil"], part["laenge"],
                    part["querschnitt"],
                    f"zwischen den Holmen, UK {frame['riegel_uk']} mm",
                    f"{key} Riegel unten",
                ))
            else:
                out.append(label(
                    frame, part["teil"], part["laenge"],
                    part["querschnitt"], part["hinweis"],
                    f"{key} {part['teil']}",
                ))
    return out


def typst_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def write_data(entries: list[dict]) -> None:
    DATA.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "// Erzeugt von tools/make_etiketten.py – nicht von Hand ändern.",
        "",
        "#let etiketten = (",
    ]
    for entry in entries:
        lines.extend([
            "  (",
            f"    kuerzel: {typst_string(entry['kuerzel'])},",
            f"    rahmen: {typst_string(entry['rahmen'])},",
            f"    teil: {typst_string(entry['teil'])},",
            f"    laenge: {typst_string(entry['laenge'])},",
            f"    querschnitt: {typst_string(entry['querschnitt'])},",
            f"    hinweis: {typst_string(entry['hinweis'])},",
            f"    benchup: {typst_string(entry['benchup'])},",
            "  ),",
        ])
    lines.extend([")", ""])
    DATA.write_text("\n".join(lines), encoding="utf-8")
    print(f"{DATA.relative_to(ROOT)}: {len(entries)} Etiketten")


if __name__ == "__main__":
    write_data(labels())
