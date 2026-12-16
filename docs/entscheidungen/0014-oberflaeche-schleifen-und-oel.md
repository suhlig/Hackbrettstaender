# Entscheidung 0014: Oberfläche: Schleifen 120/180/240 und eine Ölschicht

- **Status:** Angenommen

## Kontext

Die Oberfläche soll im Modell und in der Kalkulation nachvollziehbar sein, ohne dass sie bei jedem Neuaufbau von Hand eingetragen werden muss.

## Entscheidung

Beide Rahmen werden mit 120/180/240 geschliffen und einmal mit Holzöl behandelt: eine Schicht, 24 h Trocknung. Die Oberfläche ist im Modell gesetzt; `tools/set_finish.py` trägt sie nach einem Neuaufbau wieder ein.

Implizit ist entschieden, nur eine Ölschicht vorzusehen und die drei Schleifgänge als feste Folge in Modell und Zeitberechnung zu übernehmen.

## Konsequenzen

Die Zeit- und Trocknungswerte des Modells beruhen auf dieser Vorgabe (8 Dominos, drei Schleifgänge, eine Ölschicht: 1,2 h Arbeit plus 24 h Trocknung). Nach jedem Neubau aus dem Rezept muss `set_finish.py` laufen; das Skript ist Teil des Builds. Das fertige geölte Holz wird kräftiger und röter als der Render (Entscheidung 0016).

## Quelle

`README.md`: „Zeichnung und Kalkulation für den Kunden“, „BenchUp-App: Material, Preise und Leim“.
