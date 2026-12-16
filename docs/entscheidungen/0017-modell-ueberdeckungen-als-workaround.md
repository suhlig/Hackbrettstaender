# Entscheidung 0017: Modell-Überdeckungen als BenchUp-Workaround

- **Status:** Angenommen

## Kontext

BenchUp kann eine Verbindung nur aus zwei sich überlappenden Brettern schneiden. Die Fertigmaße der Holme und Streben sollen aber exakt sein.

## Entscheidung

Das Modell gibt den Holmen 0,2 mm und den unteren Streben 0,7 mm Überdeckung je Seite, damit BenchUp die Verbindungen schneiden kann. Geschnitten wird nach der Zuschnitttabelle; die Überdeckung verschwindet in der Fuge.

Die implizite Entscheidung ist, die Überdeckung nur als Modellierungs-Workaround zu behandeln und nicht als Fertigmaß oder Säumzugabe. Deshalb enthalten BenchUps `get_cut_list`-Längen die Überdeckung (A Holm 825,4 statt 825 mm, untere Streben 405,4/321,4 statt 404/320 mm), während die Kundenunterlagen die Fertigmaße aus `tools/build_model.py` verwenden.

## Konsequenzen

Die Stückliste der App weicht leicht von der Werkstatt-Tabelle ab. Zuschnitt, Kundenzeichnung und Etiketten müssen ihre Maße aus den Kennzahlen in `tools/build_model.py` nehmen, nicht aus `get_cut_list` (Entscheidung 0021 und Entscheidung 0023). Die Überdeckung ist bewusst klein und wird in der Fuge verdeckt.

## Quelle

`README.md`: „Zuschnitt“, „Zeichnung und Kalkulation für den Kunden“.

## Referenzen

- BenchUp [#41: Per-board cut/workshop allowance for gehrung/trim in get_cut_list and the Cutting Plan](https://github.com/zerobuck3d/benchup/issues/41) — betrifft die Längen in `get_cut_list` und die Trennung von Modell- und Werkstattmaß.
