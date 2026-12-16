#!/usr/bin/env python3
"""Schreibt die angezeigten Maße aus ``tools/build_model.py`` als Typst-Daten.

So holen Bauanleitung, Kundenzeichnung, Einkaufsliste und Etikettenlegende
jede Maßzahl aus derselben Quelle wie Modell und Zeichnungen.

    python3 tools/make_masse.py
"""
from __future__ import annotations

import json
from pathlib import Path

from build_model import massdaten
from variante import ausgabe_docs

ROOT = Path(__file__).resolve().parent.parent
OUT = ausgabe_docs() / "masse.typ"


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    daten = massdaten()
    lines = [
        "// Erzeugt von tools/make_masse.py aus tools/build_model.py – nicht von Hand ändern.",
        "",
        "#let masse = (",
    ]
    for key, value in daten.items():
        lines.append(f"  {key}: {json.dumps(value, ensure_ascii=False)},")
    lines.extend([")", ""])
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {len(daten)} Maße geschrieben")


if __name__ == "__main__":
    main()
