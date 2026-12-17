# Entscheidung 0033: Zuschnitt für zwei Ständer der Variante 2

- **Status:** Angenommen

## Kontext

Der nächste Bau umfasst zwei Ständer der Variante 2. Kette, M8-Gewindestange, Muttern und die übrigen Beschläge sind bereits eingekauft. Aus dem Bau von Variante 1 liegen rund 2 m Regalstollen-Rest vor.

Die bisherige Rechnung je Ständer ging von drei Stollen à 2,5 m aus, für zwei Ständer also sechs neue Stollen. Der Rohzuschnitt der Variante 2 braucht je Ständer zehn Teile mit 5208 mm: zwei Holme A à 875 mm roh, zwei Holme B à 906 mm roh, Traverse A 390 mm, Riegel A 310 mm, Traverse B 473 mm, Riegel B 393 mm und zwei Klötze à 40 mm. Für zwei Ständer sind es 20 Teile mit 10416 mm. Die bisherige Aufteilung in der Bauanleitung war für Variante 2 außerdem zu knapp: Stollen 1 kam auf 2604 mm und überschritt damit die 2500 mm eines Stollen.

## Entscheidung

Für beide Ständer werden 4 neue Regalstollen à 2,5 m gekauft; zusammen mit dem vorhandenen 2-m-Rest aus Variante 1 sind das 12 m Rohmaterial. Das reicht für 10416 mm Rohzuschnitt mit deutlicher Reserve; ein sechster neuer Stollen ist nicht nötig.

Der Zuschnitt wird bewusst nicht auf Kante gerechnet. Angenommen werden 20 mm Putz je Stollen (10 mm je Ende) und 5 mm Sägekerbe je Schnitt. Die Aufteilung:

| Stück | Länge | Zuschnitt | Rest nach Putz und Kerbe |
|---|---:|---|---:|
| Rest Variante 1 | 2000 mm | Holm B 906 + Holm A 875 = 1781 mm | 189 mm |
| neu 1 | 2500 mm | Holm B 906 + Holm B 906 + Traverse B 473 = 2285 mm | 180 mm |
| neu 2 | 2500 mm | Holm A 875 + Holm A 875 + Riegel B 393 + Klotz 40 = 2183 mm | 277 mm |
| neu 3 | 2500 mm | Holm B 906 + Holm A 875 + Riegel A 310 + Klotz 40 = 2131 mm | 329 mm |
| neu 4 | 2500 mm | Traverse B 473 + Riegel B 393 + Traverse A 390 + Traverse A 390 + Riegel A 310 + 2 × Klotz 40 = 2036 mm | 409 mm |

Die Reste ergeben zusammen rund 1384 mm; der knappste Stollen behält nach Putz und Kerbe rund 180 mm Luft. Die Aufteilung nutzt alle 20 Teile: 4 Holme A (875 mm roh), 4 Holme B (906 mm roh), 2 Traversen A (390 mm), 2 Traversen B (473 mm), 2 Riegel A (310 mm), 2 Riegel B (393 mm) und 4 Klötze (40 mm). Die Holm-Rohlängen enthalten die Gehrungszugabe (A 868 + 7 mm, B 897 + 9 mm).

Die vier neuen Stollen kosten 4 × 5,60 € = 22,40 €. Die Beschläge, Kette, Haken und Ösen sind bereits eingekauft und werden nicht erneut berechnet.

## Konsequenzen

Die Einkaufsliste führt für den aktuellen Bau nur die vier neuen Regalstollen (22,40 €) als Kaufposten; Beschläge, Eisenwaren und Stoppmuttern stehen dort nur als bereits vorhanden. Auch die Bauanleitung teilt die zehn Teile eines Ständers für Variante 2 auf drei Stollen auf, ohne über die Stollenlänge zu laufen, und die Kundenzeichnung verweist für den gemeinsamen Zuschnitt auf die Einkaufsliste.

Für die Kalkulation je Ständer bleibt es bei drei Stollen à 2,5 m aus Neumaterial (16,80 €) plus anteiligen Beschlägen und Verbrauchspauschale. Der aktuelle Einkauf für beide Ständer ist mit 22,40 € Holz niedriger, weil der Rest aus Variante 1 und die bereits gekauften Beschläge genutzt werden.

## Quelle

`docs/einkaufsliste.typ`; `docs/bauanleitung.typ`; `docs/kundenzeichnung.typ`; `README.md`; `docs/regalstollen-bauhaus.md`.

## Referenzen

- [Entscheidung 0026](0026-baumarktdaten-und-einkaufsliste-generiert.md) — die Einkaufsliste ist ein auftragsbezogenes Blatt und kein statischer Katalog.
- [Entscheidung 0030](0030-zuschnitt-aus-drei-regalstollen.md) — bisherige Aufteilung je Ständer aus Neumaterial; die neue Aufteilung verteilt die Teile weniger knapp.
- [Entscheidung 0031](0031-varianten-als-delta-dateien.md) — Variante 2 ist als Delta-Datei festgehalten.
