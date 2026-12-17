#!/usr/bin/env python3
"""Wählt eine Variante und liefert Delta-Datei und Ausgabepfade.

Eine Variante ist eine TOML-Datei unter ``varianten/<name>.toml`` mit nur den
Kennzahlen, die von den Standardwerten in ``tools/build_model.py`` abweichen.
``HBS_VARIANTE=<name>`` wählt sie für den Build und alle Generatoren; ohne die
Variable bleibt alles beim Standard und schreibt nach ``docs/``.

Die Varianten-Datei ist von Hand gepflegt und darf kommentiert werden; deshalb
TOML und nicht das maschinell erzeugte JSON-Format der Rezepte und Typst-Daten.
"""
from __future__ import annotations

import os
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VARIANTEN = ROOT / "varianten"
_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*$")


def aktive_variante() -> str | None:
    name = os.environ.get("HBS_VARIANTE", "").strip()
    if not name:
        return None
    if not _NAME.fullmatch(name):
        raise SystemExit(
            f"HBS_VARIANTE={name!r}: erlaubt sind Buchstaben, Ziffern, '-' und '_'"
        )
    return name


def anzeige_name() -> str:
    """Anzeigename der aktiven Variante, z. B. "Variante 1"; sonst leer."""
    name = aktive_variante()
    return f"Variante {name}" if name else ""


def dokument_titel() -> str:
    """Haupttitel des Dokuments mit Variante, sofern eine gewählt ist."""
    anzeige = anzeige_name()
    return f"Hackbrettständer – {anzeige}" if anzeige else "Hackbrettständer"


def datei(name: str) -> Path:
    return VARIANTEN / f"{name}.toml"


def ausgabe_wurzel() -> Path:
    name = aktive_variante()
    return VARIANTEN / name if name else ROOT


def ausgabe_docs() -> Path:
    name = aktive_variante()
    return ausgabe_wurzel() / "docs"


def bup_datei() -> Path:
    return ausgabe_wurzel() / "hackbrettstaender.bup"


def lade_deltas(name: str) -> dict[str, object]:
    path = datei(name)
    if not path.is_file():
        raise SystemExit(f"Variante {name!r} nicht gefunden: {path.relative_to(ROOT)}")
    try:
        with path.open("rb") as handle:
            daten = tomllib.load(handle)
    except tomllib.TOMLDecodeError as exc:
        raise SystemExit(f"{path.relative_to(ROOT)}: ungültiges TOML: {exc}") from exc
    return daten
