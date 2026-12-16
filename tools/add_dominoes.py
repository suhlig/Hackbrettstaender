#!/usr/bin/env python3
"""Add the eight domino joints to a BenchUp project built from build.bup.jsonl.

BenchUp's core has a Domino joint (a loose tenon with two pockets), but the
CLI's ``add_joint`` tool still offers only the six older kinds, so this script
writes the connection the same way the app does: into the project file.

The boards must overlap by a fraction of a millimetre where they meet, which
which is why build.bup.jsonl makes the uprights 0.2 mm and the lower rails
1.4 mm longer than the finished part. The joint cuts that overlap back to one seam and
leaves a 20 x 6 mm pocket, 20 mm deep, in both boards — a Domino 6 x 40.

Usage:
    python3 tools/add_dominoes.py hackbrettstaender.bup
"""

from __future__ import annotations

import gzip
import json
import sys
import uuid
from pathlib import Path

from build_model import (
    DOMINO_BREITE,
    DOMINO_CLEARANCE,
    DOMINO_DICKE,
    DOMINO_SCHLITZ_TIEFE,
)

# A Domino 6 x 40 leaves 20 mm in each board; the pockets are 6 mm thick and
# 20 mm wide, with 0.1 mm clearance for the glue. Die Maße stehen einmal in
# tools/build_model.py (Millimeter, hier in Meter umgerechnet).
POCKET_WIDTH = DOMINO_BREITE / 1000.0
POCKET_THICKNESS = DOMINO_DICKE / 1000.0
POCKET_DEPTH = DOMINO_SCHLITZ_TIEFE / 1000.0
CLEARANCE = DOMINO_CLEARANCE / 1000.0

# depth_axis: the direction the first board goes into the second; width_axis:
# the axis the 20 mm pocket width is spread across; the third axis takes the
# 6 mm thickness.
TOP_JOINT = {"depth_axis": 2, "width_axis": 0}  # stile end into the top rail
BOTTOM_JOINT = {"depth_axis": 0, "width_axis": 2}  # lower rail end into the stile


def settings(axes: dict) -> dict:
    return {
        "kind": "Domino",
        "depth_axis": axes["depth_axis"],
        "width_axis": axes["width_axis"],
        "width_ratio": 0.5,
        "height_ratio": 0.5,
        "fingers": 4,
        "pocket_width": POCKET_WIDTH,
        "pocket_thickness": POCKET_THICKNESS,
        "pocket_depth": POCKET_DEPTH,
        "pocket_count": 1,
        "dovetails": 1,
        "dovetail_width": None,
        "dovetail_pin_width": 0.005,
        "taper_degrees": 8.0,
        "clearance": CLEARANCE,
        "trim": "None",
        "trim_axis": None,
        "keep_end": "Lower",
    }


def pairs(ids: dict[str, int]) -> list[tuple[int, int, dict]]:
    """The eight corners: (a, b, settings) for every frame and side."""
    found = []
    for frame in ("A", "B"):
        for side in ("links", "rechts"):
            holm = ids[f"{frame} Holm {side}"]
            found.append((holm, ids[f"{frame} Traverse oben"], settings(TOP_JOINT)))
            found.append((ids[f"{frame} Riegel unten"], holm, settings(BOTTOM_JOINT)))
    return found


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    path = Path(sys.argv[1])
    document = json.loads(gzip.decompress(path.read_bytes()))
    model = document["model"]
    names = {obj["name"]: int(id) for id, obj in model["objects"].items()}

    existing = {
        (min(connection["members"]), max(connection["members"]))
        for connection in model["connections"].values()
    }
    next_id = int(model["next_id"])
    added = 0
    for a, b, joint_settings in pairs(names):
        key = (min(a, b), max(a, b))
        if key in existing:
            continue
        next_id += 1
        model["connections"][str(next_id)] = {
            "members": [a, b],
            "entry_face": None,
            "operation": {"Joinery": joint_settings},
        }
        existing.add(key)
        added += 1
    model["next_id"] = next_id

    # A fresh connection id per save keeps the history readable, as the app does.
    document.setdefault("history", {})
    path.write_bytes(
        gzip.compress(json.dumps(document, ensure_ascii=False, separators=(",", ":")).encode())
    )
    print(f"{added} Domino-Verbindungen eingetragen, {len(existing)} insgesamt")


if __name__ == "__main__":
    main()
