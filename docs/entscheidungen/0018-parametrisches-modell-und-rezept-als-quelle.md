# Entscheidung 0018: Parametrisches Modell und Rezept als Quelle

- **Status:** Angenommen

## Kontext

Die Geometrie soll änderbar sein, ohne das BenchUp-Modell von Hand zu bearbeiten. Modell, Kundenunterlagen und Etiketten sollen aus denselben Kennzahlen entstehen.

## Entscheidung

Alle Maße rechnet `tools/build_model.py` aus wenigen Kennzahlen aus und schreibt daraus das Rezept `build.bup.jsonl`; `tools/make_masse.py` exportiert dieselben angezeigten Maße als `docs/masse.typ`, und die Zeichnungen holen ihre Geometrie direkt aus dem Skript. Wer etwas ändern will, ändert die Konstanten oben im Skript und baut die Datei neu. Die wichtigsten Stellschrauben stehen in Entscheidung 0004.

Die Quelle ist das Rezept, nicht die zuletzt gespeicherte App-Datei. Das `Makefile` baut `.bup`, Ansichten, PDFs, Kundenunterlagen, Einkaufsliste und Etiketten mit genauen Abhängigkeiten und erzeugt nur, was sich geändert hat. `make clean` löscht die erzeugten Dateien; alles ist aus den Quellen neu baubar.

Implizit ist entschieden, die Konstanten im Skript als einzige Wahrheit für Maße zu verwenden und erzeugte Dateien nicht als Quelle zu pflegen.

## Konsequenzen

Änderungen an Maßen erfolgen im Skript und mit anschließendem Neubau. Alle abgeleiteten Dokumente müssen dieselben Kennzahlen nutzen, sonst driften sie auseinander. Der Build benötigt Python, BenchUp-CLI und Typst; die erzeugten PDFs sind in `.gitignore` ausgenommen (Entscheidung 0027).

## Quelle

`README.md`: „Anpassen“, „Dateien“, „Die `.bup` ist ein Build-Produkt“.

## Referenzen

- [Entscheidung 0031](0031-varianten-als-delta-dateien.md) — Varianten ändern nur einzelne Kennzahlen per Delta-Datei; die Standardwerte in `tools/build_model.py` bleiben die gemeinsame Quelle.
