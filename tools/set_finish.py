#!/usr/bin/env python3
"""Setzt die Oberfläche des Hackbrettständers im BenchUp-Projekt.

Nach dem Neuaufbau aus dem Rezept fehlt die Oberfläche: ``build.bup.jsonl``
enthält nur Geometrie. Dieses Skript trägt dieselben Werte ein, die in
``tools/build_model.py`` stehen, damit ein Neubau nicht ohne Schleifen und
Ölen dasteht:

* beide Rahmen schleifen mit 120, 180 und 240
* eine Schicht Holzöl, 24 h Trocknung

Der Schritt ist idempotent und arbeitet auf der Projektdatei.

    python3 tools/set_finish.py hackbrettstaender.bup
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from build_model import (
    OIL_COATS,
    OIL_DRYING_HOURS,
    OIL_FINAL_DRYING_HOURS,
    OIL_MINUTES_PER_M2,
    SANDING_GRITS,
)

FRAME_NAMES = ("Rahmen B vorn", "Rahmen A hinten")


def benchup(path: Path, tool: str, arguments: dict) -> dict:
    result = subprocess.run(
        ["benchup", "call", str(path), tool, json.dumps(arguments, ensure_ascii=False)],
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    path = Path(sys.argv[1])
    scene = benchup(path, "get_scene", {"depth": 0})
    ids = [
        obj["id"]
        for obj in scene["objects"]
        if any(obj["name"].startswith(name) for name in FRAME_NAMES)
    ]
    if len(ids) != 2:
        sys.exit(f"{path}: erwartet zwei Rahmen, gefunden: {ids}")

    result = benchup(
        path,
        "set_finish",
        {
            "ids": ids,
            "sanding_grits": SANDING_GRITS,
            "varnish": {
                "enabled": True,
                "coats": OIL_COATS,
                "minutes_per_m2": OIL_MINUTES_PER_M2,
                "drying_hours": OIL_DRYING_HOURS,
                "final_drying_hours": OIL_FINAL_DRYING_HOURS,
                "sheen": "matte",
            },
        },
    )
    finish = result["finish"]
    print(
        f"{path}: {len(result['modified'])} Objekte geschliffen "
        f"({', '.join(map(str, finish['sanding_grits']))}) und "
        f"{finish['varnish']['coats']}× geölt"
    )


if __name__ == "__main__":
    main()
