# Entscheidung 0004: Auflagen, Neigung und gekoppelte Geometrie

- **Status:** Angenommen

## Kontext

Die Auflagehöhen und ihr Abstand bestimmen die Spielhaltung. Die Rahmenwinkel, die Kreuzungshöhe und die Standfläche sollen daraus folgen, statt einzeln von Hand gepflegt zu werden.

## Entscheidung

Die vordere Auflage (Klotz-Oberkante) liegt 710 mm, die hintere 800 mm über dem Boden, beide 320 mm auseinander. Damit liegt das Hackbrett mit etwa 15,7° nach vorn geneigt auf.

Alle Maße rechnet `tools/build_model.py` aus wenigen Kennzahlen aus:

- `AUFLAGE_VORN`, `AUFLAGE_HINTEN` und `AUFLAGE_ABSTAND` legen die drei Kernmaße fest; Neigung, Kreuzungshöhe und Standflächentiefe folgen daraus.
- `STAND_BREITE` ist die äußere Breite der Standfläche und zugleich die Außenbreite von Rahmen B; Rahmen A bleibt schmaler.
- `STAND_TIEFE` ist die äußere Fußspannweite auf dem Boden und nicht die 369 mm Gesamttiefe des Stellmaßes.
- `SEITENVORGABE` wählt, welches der vier gekoppelten Maße vorgegeben wird: `"stand_tiefe"`, `"loch_hoehe"`, `"loch_abstand_vorn"` oder `"loch_abstand_hinten"`. Die anderen drei und der Fußversatz folgen automatisch; Füße weiter außen bedeuten flachere Rahmen, höhere Kreuzung/Bohrung und längere Lochabstände. Rahmenhöhen, Sägeblattwinkel, lokale Riegelunterkanten und die 60-mm-Kreuzungszone ändern sich mit. Die Lochabstände ab Mitte Fußgehrung sind 387 mm (Rahmen B) und 380 mm (Rahmen A), gerundet aus den exakten Winkeln.
- `RIEGEL_LICHT_VORN` setzt die lichte Höhe unter der unteren Strebe von Rahmen A (Standard 120 mm über dem Boden); die Strebe von Rahmen B bleibt bei `RIEGEL_UNTEN_HOEHE` (80 mm über dem Fuß).
- `MATERIAL_STAERKE`, `MATERIAL_BREITE` (fertig gehobelt) und `RAHMEN_HINTEN_BREITE` legen Material und Rahmenbreiten fest.

Die implizite Entscheidung ist, die Geometrie nicht im Modell oder in der App zu pflegen, sondern über diese Konstanten und einen Neuaufbau zu ändern; mit `SEITENVORGABE` wird bewusst genau ein Maß als führend vorgegeben.

## Konsequenzen

Eine Änderung an einer Kennzahl zieht Winkel, Längen, Kreuzungshöhe und Zuschnitt mit. Modell, Kundenunterlagen und Etiketten bleiben nur dann konsistent, wenn sie alle aus denselben Konstanten in `tools/build_model.py` erzeugt werden (Entscheidung 0018 und Entscheidung 0021).

## Quelle

`README.md`: „Die Idee“, „Maße“, „Anpassen“.

## Referenzen

- [Entscheidung 0031](0031-varianten-als-delta-dateien.md) — Varianten geben dieselben Kennzahlen nur abweichend vor.
