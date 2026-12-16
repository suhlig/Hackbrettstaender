# Entscheidung 0023: Werkstatt-Etiketten im eigenen Layout für den Thermoking

- **Status:** Angenommen

## Kontext

Die gesägten Teile sollen in der Werkstatt eindeutig beschriftet sein. BenchUp legt unter `Tools → Print Workshop Labels…` ein Etikett je Teil an, aber immer auf A4; eine Seitengröße lässt sich dort nicht einstellen. Der Thermoking ist ein Zijiang ZJ-58 mit 58-mm-Rolle und kennt nur 57,86 mm Breite – der A4-Export passt dort nicht.

## Entscheidung

`make etiketten` baut `docs/etiketten.pdf` selbst: eine Seite je Bauteil, 57,86 × 64,21 mm, die Standardseite des Druckertreibers mit 48 mm nutzbarer Breite. Auf jedem der zehn Etiketten stehen Rahmen, Teil, Fertigmaß, Querschnitt und bei den Holmen der Sägeblattwinkel für die Fußgehrung. Die Fußzeile nennt den Namen aus dem BenchUp-Outliner, zum Beispiel „B Holm rechts“; damit findet man das Teil auch dann im Modell, wenn man nur das Etikett in der Hand hat. Die Daten kommen aus `tools/make_etiketten.py`, also aus denselben Kennzahlen wie Modell und Kundenunterlagen.

Alle Schriften sind schwarz und mindestens 7 pt groß: Der Drucker arbeitet mit 203 dpi und kann kein Grau; kleine Grade und helle Töne zerfallen in einzelne Punkte. Deshalb ist auch die Fußzeile so gesetzt und nicht als feine graue Zeile.

`docs/etiketten-legende.pdf` zeigt ein Etikett in Originalgröße mit nummerierten Erklärungen, die Schritte zum Nachschlagen des Namens in BenchUp und die Zuordnung aller zehn Etiketten zu den Outliner-Namen. Die Legende ist für A4 gedacht; das Etikettenlayout teilen sich beide Dokumente über `docs/vorlagen/etikett.typ`.

`make etiketten-drucken` schickt das PDF mit `print-scaling=none` direkt an den Thermoking. Wer über den Druckdialog geht, wählt die Seitengröße „57,86 × 64,21 mm“ und „tatsächliche Größe“ (100 %), damit nichts beschnitten oder verkleinert wird. Für eine andere Rolle stehen die Maße in `docs/vorlagen/etikett.typ`.

Implizit ist entschieden, ein eigenes Etikettenlayout statt des BenchUp-Exports zu bauen, das gemeinsame Layout für Rollen- und A4-Dokument in einer Vorlage zu teilen, die Outliner-Namen als Brücke zwischen Papier und Modell aufzunehmen und Schriftgröße sowie Kontrast an die 203-dpi-Technik anzupassen.

## Konsequenzen

Die Etiketten sind auf eine bestimmte Rolle und einen bestimmten Drucker zugeschnitten; für andere Rollen müssen die Maße in der Vorlage geändert werden. Der direkte Druckweg umgeht Skalierung, der Dialogweg verlangt manuelle Einstellungen. Die Legende dokumentiert die Zuordnung der zehn Etiketten. Die Etikettendaten hängen an denselben Kennzahlen wie Modell und Kundenunterlagen.

## Quelle

`README.md`: „Etiketten für die gesägten Teile“, „Dateien“.
