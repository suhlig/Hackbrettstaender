# Entscheidung 0003: Rahmenmaße und Klappbarkeit

- **Status:** Angenommen

## Kontext

Zwei Rahmen sollen sich ineinanderklappen lassen und dabei das Instrument sicher tragen. Rahmen A steht hinten, Rahmen B vorn.

## Entscheidung

- **Rahmen A** (hinten) ist 400 × 865 mm groß, schmaler und höher und trägt die hintere Auflage.
- **Rahmen B** (vorn) ist 484 × 823 mm groß, breiter und tiefer und trägt die vordere, tiefere Auflage auf zwei Klötzen.
- Rahmen A ist schmaler als B (400 gegen 484 mm), damit er sich beim Zusammenklappen in die Öffnung von B drehen lässt.
- An der Kreuzung stehen die Holme 2 mm auseinander, sodass die Kunststoffscheibe dazwischen Platz hat.
- Rahmen B wird etwa 80–100 mm schmaler als das Instrument gewählt, damit es seitlich nicht übersteht.
- Das zusammengeklappte Paket ist etwa 38 mm dick.

Die Maße sind auf das konkrete Instrument ausgelegt. Die implizite Entscheidung ist, die Hauptmaße unmittelbar aus der Klappbarkeit und der Instrumentenbreite abzuleiten und die Breite von A so zu wählen, dass A in B passt.

## Konsequenzen

Rahmen A kann nicht breiter als die Öffnung von B werden. Änderungen an Instrument, Rahmentiefe oder Klappmechanik wirken auf beide Rahmen und die gekoppelte Geometrie (Entscheidung 0004). Ein anderes Hackbrett erfordert das Anpassen der Konstanten in `tools/build_model.py` und einen Neubau.

## Quelle

`README.md`: „Die Idee“, „Maße“, „Anpassen“, „Annahmen und offene Punkte“.
