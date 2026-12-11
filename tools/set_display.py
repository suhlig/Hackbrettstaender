#!/usr/bin/env python3
"""Setzt im BenchUp-Projekt Anzeige-Einheit und Flächendarstellung.

Nach ``benchup new`` stehen die Einheiten wieder auf Metern und die
Flächendarstellung auf *Materials*; die eingefärbten Bretter erscheinen dann
als violetter Platzhalter. Dieses Skript stellt beides wieder her und ergänzt
so den Neuaufbau aus dem Rezept.

    python3 tools/set_display.py hackbrettstaender.bup

Erwartet eine gzip-komprimierte .bup, wie sie ``benchup new``/``benchup call``
schreibt (nicht das von der App gespeicherte PNG-Format).
"""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    path = Path(sys.argv[1])
    data = path.read_bytes()
    if data[:2] != b"\x1f\x8b":
        sys.exit(f"{path}: erwartet eine gzip-komprimierte .bup (frisch mit benchup new gebaut)")
    document = json.loads(gzip.decompress(data))
    display = document.setdefault("display", {})
    display.setdefault("units", {})["length"] = "millimeters"
    display["face_style"] = "Shaded"
    path.write_bytes(
        gzip.compress(json.dumps(document, ensure_ascii=False, separators=(",", ":")).encode())
    )
    print(f"{path}: Anzeige auf Millimeter und Shaded gesetzt")


if __name__ == "__main__":
    main()
