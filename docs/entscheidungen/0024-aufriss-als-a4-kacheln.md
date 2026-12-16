# Entscheidung 0024: 1:1-Aufriss als gekachelte A4-Seiten

- **Status:** Angenommen

## Kontext

Für die Werkstatt soll die Seitenansicht des X-Bocks in Originalgröße verfügbar sein. Große Einzelblätter oder ein Plotter stehen nicht zur Verfügung; gedruckt wird auf A4.

## Entscheidung

`docs/aufriss-1zu1.pdf` ist der 1:1-Aufriss der Seitenansicht (X-Bock): 16 A4-Kacheln in einem 4 × 4-Raster mit 16 mm Überlappung, Kachelnummern, grünen Passkreuzen und einem 200-mm-Kontrollmaß, dazu ein Übersichtsblatt mit Kachelplan und Hinweisen.

Gedruckt wird auf A4 mit 100 % / „Tatsächliche Größe“. Die Kacheln werden an der gestrichelten Trimmlinie auf 184 × 256 mm beschnitten und an den Passkreuzen deckungsgleich übereinandergelegt. Die Geometrie entspricht der Vorlage `tmp/hackbrettstaender-seite.svg`; erzeugt wird das PDF von `tools/make_aufriss.py` (SVGs und Typst-Datei) und `typst`. `make aufriss` baut es neu.

Implizit ist entschieden, den 1:1-Aufriss zu kacheln statt große Blätter zu verwenden, Passkreuze und ein Kontrollmaß als Qualitätssicherung für den Druck einzubauen und die Kacheln im Repository erzeugbar zu halten.

## Konsequenzen

Die Werkstatt braucht Schere oder Cutter und Klebeband, um die 16 Kacheln zusammenzusetzen. Ohne Skalierung beim Drucken ist der Aufriss maßhaltig; das 200-mm-Kontrollmaß prüft das Ergebnis. Die Kacheln liegen erzeugt in `docs/aufriss-kacheln/`, die Typst-Quelle in `docs/aufriss-1zu1.typ`.

## Quelle

`README.md`: „Zeichnung und Kalkulation für den Kunden“, „Dateien“, `Makefile`.
