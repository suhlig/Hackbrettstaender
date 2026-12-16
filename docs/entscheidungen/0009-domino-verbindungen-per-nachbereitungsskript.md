# Entscheidung 0009: Domino-Verbindungen per Nachbereitungsskript ins Modell schreiben

- **Status:** Angenommen

## Kontext

Die acht Rahmenecken sollen als echte Holzerbindung im Modell stehen und nicht nur als Notiz. Die BenchUp-App bietet die Domino-Verbindung an, das CLI noch nicht.

## Entscheidung

Die acht Verbindungen sind im Modell als echte Holzerbindung enthalten: Tasche 20 × 6 mm, 20 mm tief, 0,1 mm Spiel. Weil das CLI die Verbindung nicht anbietet, schreibt `tools/add_dominoes.py` sie direkt in die Projektdatei. Das Skript ist mehrfach ausführbar und muss nach jedem Neubau aus dem Rezept laufen.

Implizit ist damit entschieden, für eine Modellfunktion, die das CLI nicht abbildet, direkt in die Projektdatei zu schreiben, statt die Verbindung nur zu dokumentieren oder auf das CLI zu warten.

## Konsequenzen

Der Build in `Makefile` enthält den Schritt `python3 tools/add_dominoes.py` nach dem Batch-Aufbau. Wer die `.bup` neu aus dem Rezept baut, muss das Skript mitlaufen lassen, sonst fehlen die Dominos. Durch die Domino-Taschen greifen weitere BenchUp-Einschränkungen, insbesondere bei der Kantenrundung (Entscheidung 0015).

## Quelle

`README.md`: „Bau“, „Dateien“, „Annahmen und offene Punkte“.

## Referenzen

- BenchUp [#37: add_joint/set_joint reject Domino, Biscuit, Groove and LooseTongue, which the core and the app already have](https://github.com/zerobuck3d/benchup/issues/37) — genau die Lücke, für die `tools/add_dominoes.py` als Workaround existiert.
- BenchUp [#38: Router profiles fail on a board with a domino/biscuit pocket: “Each body must be a closed solid”](https://github.com/zerobuck3d/benchup/issues/38) — Folge der Domino-Taschen für die Kantenrundung, ausgeführt in [Entscheidung 0015](0015-kantenrundung-nur-in-der-werkstatt.md).
