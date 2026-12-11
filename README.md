# Hackbrettständer

Faltbarer X-Bock für ein Hackbrett, gebaut aus zwei geschlossenen Rechteckrahmen aus Buchen-Leimholz. Alle Teile kommen aus **Regalstollen 2500 × 43 × 19 mm** (Bauhaus, keilgezinkt), es wird nichts anderes Material gebraucht.

Vorbild war ein Ständer von Petutschnigg: zwei Rahmen, die sich in der Mitte überkreuzen, dort verschraubt sind und sich flach ineinanderlegen lassen.

![Isometrie](docs/iso.png)

## Die Idee

Der Ständer besteht aus genau zwei Rahmen, die gegeneinander geneigt und an ihren Kreuzungspunkten verschraubt sind. Dadurch entsteht in der Seitenansicht ein X, in der Frontansicht liegen beide Rahmen fast deckungsgleich hintereinander.

- **Rahmen A** (hoch, hinten) ist 900 × 800 mm groß und trägt die hintere Auflage.
- **Rahmen B** (flach, vorn) ist 810 × 710 mm groß und trägt die vordere, tiefere Auflage.

Rahmen B ist bewusst kleiner als A (810 × 710 gegen 900 × 800 mm); an der Kreuzung liegen die Stiele 2 mm auseinander, sodass sich die Rahmen berührungsfrei ineinanderdrehen lassen. Zum Transport werden sie um die beiden Bolzen zusammengeklappt und liegen dann als Paket von etwa 40 mm Dicke übereinander.

Weil die beiden oberen Traversen nicht auf gleicher Höhe liegen (B liegt 78 mm tiefer), liegt das Hackbrett mit etwa 12° nach vorn geneigt auf – so, wie man es spielt.

![Seitenansicht](docs/seite.png)

## Maße

| Größe | Wert |
|---|---|
| Stellmaß (B × T × H) | 900 × 416 × 693 mm |
| Rahmen A außen | 900 × 800 mm |
| Rahmen B außen | 810 × 710 mm |
| Alle Bauteile | 43 × 19 mm |
| Eckverbindung | 8 × Domino 6 × 40 mm, je 20 mm in beiden Teilen |
| Neigung je Rahmen | 30° (Öffnungswinkel 60°) |
| Kreuzungshöhe / Schrauben | 325 mm über dem Boden, 2 × Gewindestange M8 mit Stoppmutter |
| Abstand der beiden Auflagen | 374 mm |
| Neigung der Auflagefläche | ca. 12° (vorn tiefer) |
| Auflagefläche je Traverse | 19 mm breit, 900 bzw. 810 mm lang |
| Füße | die unteren Stielenden, auf 30° angeschrägt, Auflage je 43 × 22 mm |
| Standfläche | rund 400 mm tief, vier Füße |
| Kanten | R3 gerundet, an der Kreuzung und den Fugen scharf |
| Öffnung begrenzen | Kette mit Haken, in Gliedern verstellbar |

## Holzton

![Buchenoberfläche der Regalstollen](docs/buche-textur.jpg)

Die Bretter sind im Modell in einem warmen Bucheton eingefärbt (RGB 208/168/150), der aus der Oberfläche der Regalstollen entnommen ist – die Textur liegt als `docs/buche-textur.jpg` im Repo. BenchUp kann keine Bildtexturen auf Materialien legen, sondern Flächen nur einfarbig einfärben, deshalb steht der Farbton stellvertretend für die Maserung. Nach dem Ölen wird das Holz etwas kräftiger und röter als im Render.

Damit der Ton in BenchUp auch zu sehen ist, muss die Flächendarstellung (**face style**) auf **Shaded** stehen. In der Voreinstellung **Materials** färbt BenchUp die Flächen nach ihrem Material; das selbst angelegte Stollen-Material hat keine eigene Farbe und erscheint dann als violetter Platzhalter. Die Einstellung lässt sich nicht über das Rezept setzen, sondern nur in der App oder direkt als `display.face_style` in der `.bup`-Datei.

## Zuschnitt

Acht Teile, fertig auf Länge. Die obere Traverse läuft über die volle Rahmenbreite, die Stiele stehen von ihr bis zum Boden; die untere Strebe sitzt zwischen den Stielen und lässt unten 80 mm für die Füße frei. Die Dominos kommen als Verbindungsmittel dazu, am Holz braucht es keine Zugabe – außer an den Stielenden, dort nimmt die Fußgehrung 11 mm weg.

| Teil | Länge | Stück |
|---|---|---|
| Rahmen A, Traverse oben | 900 mm | 1 |
| Rahmen A, Riegel unten (zwischen den Stielen) | 814 mm | 1 |
| Rahmen A, Stiel links/rechts | 757 mm | 2 |
| Rahmen B, Traverse oben | 810 mm | 1 |
| Rahmen B, Riegel unten (zwischen den Stielen) | 724 mm | 1 |
| Rahmen B, Stiel links/rechts | 667 mm | 2 |

Die Stiele reichen vom Boden bis zur oberen Traverse und sind deshalb um deren Stärke kürzer als die Rahmenhöhe: 800 − 43 = 757 und 710 − 43 = 667 mm. Die untere Strebe sitzt zwischen ihnen: 900 − 86 = 814 und 810 − 86 = 724 mm. Zum Zuschnitt kommen an den Stielen 11 mm zu, die die 30°-Gehrung an den Fußenden wieder wegnimmt.

Die Tabelle nennt Fertigmaße. Das Modell gibt den Stielen und den unteren Streben 0,2 mm Überdeckung, weil BenchUp eine Verbindung nur aus zwei sich überlappenden Brettern schneiden kann; deshalb stehen im Zuschnitt des Modells 757,2 / 667,2 und 814,4 / 724,4 mm. Geschnitten wird nach der Tabelle, die 0,2 mm verschwinden in der Fuge.

Das reicht aus **drei Stollen à 2,5 m**:

- Stollen 1: 900 + 814 + 757 = 2471 mm
- Stollen 2: 810 + 724 + 757 = 2291 mm
- Stollen 3: 667 + 667 = 1334 mm

Drei Stollen à 5,60 € sind **16,80 €** Holz und rund 4,1 kg. Preise, Gewichte und der Bestand in den Märkten im Umkreis stehen in `docs/regalstollen-bauhaus.md`; die Tabellen dort werden von `tools/refresh_bauhaus.py` aus den Produktseiten erzeugt.

## Beschläge

Zwei Bolzen halten den Ständer zusammen, je einer pro Kreuzung. Sie werden einmal eingestellt und bleiben dann: Beim Auf- und Abbau wird nichts gelöst, die Rahmen drehen sich um die Bolzen. Nichts davon muss festgezogen werden, die Stoppmutter hält die Einstellung.

| Teil | Größe | Stück je Ständer |
|---|---|---|
| Gewindestange, auf 120 mm gekürzt | M8, verzinkt | 2 |
| Kunststoffscheibe in den 2-mm-Spalt | 17 × 8,4 mm | 2 |
| Unterlegscheibe außen | 25 × 8,4 mm | 4 |
| Stoppmutter | M8, DIN 985 | 4 |

Die Gewindestange liegt bei Bauhaus als Meterware (1 m, Art. 24579829); daraus werden acht Bolzen, also vier Ständer. Scheiben und Muttern gibt es nur im Gebinde (Art. 10776932, 10826693, 30585133). Je Ständer sind das rund 2,50 € Beschläge. Preise, Gewichte, die vollständigen Produktlinks der passenden Varianten und der Bestand je Markt stehen in `docs/beschlaege-bauhaus.md`.

Der Bolzen läuft durch die 19 mm breite Kante des Stiels, nicht durch die 43-mm-Fläche. Deshalb sitzt die Kunststoffscheibe mit 17 mm genau im Spalt, während die Unterlegscheibe mit 25 mm seitlich über die Kante steht – das ist unkritisch, Bauhaus führt in der 8,4-mm-Reihe aber keine kleinere. Wer es bündig will, nimmt DIN-125-Scheiben (16 mm) vom Schraubenhändler.

### Schlossschrauben: geprüft, nicht empfohlen

Eine Schlossschraube wäre die naheliegende Alternative, weil ihr Kopf das Verdrehen übernimmt und die Mutter nur noch die Einstellung halten müsste. Sie geht aber nur knapp auf: Bauhaus führt sie bis **M8 × 100** (Art. 23660289, 1,12 €/Stück), und bei 88 mm Kreuzung bleiben nach Mutter (8 mm) und zwei Scheiben (1–2 mm) etwa 2 mm Luft – eine Einstellreserve gibt es nicht. Die Kunststoffscheibe im 2-mm-Spalt fällt weg, weil der Vierkant unter dem Kopf 8 mm breit ist und die Fuge ausfüllt; die Rahmen würden dann auf Metall reiben. Der Kopf ist mit 16–18 mm fast so breit wie die 19-mm-Kante des Stiels und steht mit dem Rand leicht über. Vor allem aber spricht der Bestand dagegen: 8 × 100 mm liegt derzeit in keinem Markt im 50-km-Radius, die Gewindestange in fast allen. Es bleibt bei der Stange.

## Bau

Jede der acht Ecken ist ein stumpfer Stoß mit einem **Domino 6 × 40 mm**. Für 43 × 19 mm Buchenleimholz ist das die passende Verbindung: 6 mm sind ein Drittel der 19 mm Dicke, und der Stoß behält den vollen Querschnitt. Eine Überblattung würde die Ecke genau dort auf 9,5 mm halbieren, wo das größte Moment sitzt. Getragen wird der Stoß ohnehin auf Druck – der Stiel steht unter der Traverse –, der Domino hält die Ecke in Form und nimmt die Kräfte aus Aufstellen, Anlehnen und Rangieren.

Der Domino steht in der Rahmenebene und geht je 20 mm in beide Teile. Quer liegt er mittig in der 19-mm-Dicke, also 6,5 mm Fleisch je Seite. In der 43-mm-Richtung liegt er ebenfalls mittig, mit der Mittellinie 21,5 mm von jeder Kante: an den oberen Ecken heißt das 21,5 mm vom Traversenende (Schlitzkante 11,5 mm), an den unteren 21,5 mm über der Unterkante der Strebe, also 101,5 mm über dem Fuß. An der Kreuzung bleibt es bei den zwei M8-Bolzen: Dort würde ein Domino das Falten verhindern.

Die acht Verbindungen sind im Modell als echte Holzerbindung enthalten (`Domino`, Tasche 20 × 6 mm, 20 mm tief, 0,1 mm Spiel), nicht nur als Notiz. Die BenchUp-App bietet die Verbindung an, das CLI noch nicht: `tools/add_dominoes.py` schreibt sie deshalb direkt in die Projektdatei (siehe „Von Grund auf neu bauen“).

Die vollständige Anleitung – Reihenfolge, Maschineneinstellungen, Anreißmaße, Prüfpunkte und Fehlersuche – steht als **`docs/bauanleitung.pdf`** zum Ausdrucken bereit, die Typst-Quelle liegt daneben in `docs/bauanleitung.typ`.

## Klappen

Rahmen B um die beiden Bolzen in die Öffnung von Rahmen A drehen. Es wird nichts gelöst: Die Bolzen bleiben, wo sie sind, Werkzeug braucht nur der Aufbau der Rahmen selbst. Die beiden Rahmen liegen dann ineinander, das Paket ist etwa 40 mm dick.

## Anpassen

Alle Maße stehen im Rezept `build.bup.jsonl`; wer etwas ändern will, ändert dort und baut die Datei neu (siehe unten). Die wichtigsten Stellschrauben:

- **Brettbreite:** Rahmen A etwa 100 mm schmaler wählen als das Instrument, damit es seitlich nicht übersteht.
- **Neigung der Rahmen:** 30° je Seite ergeben eine gutmütige Standfläche. Weniger Neigung macht den Ständer tiefer im X, aber flacher im Stand.
- **Neigung des Bretts:** hängt an der Höhendifferenz der beiden Auflagen. Rahmen B um 10 mm höher setzt die Neigung um etwa 1,5° zurück.
- **Auflagenabstand:** folgt aus Neigung und Kreuzungshöhe; 374 mm passt für ein Hackbrett von etwa 40 cm Tiefe.

## Dateien

| Datei | Inhalt |
|---|---|
| `hackbrettstaender.bup` | BenchUp-Projekt mit beiden Rahmen, den acht Dominos, Maßen und Notizen |
| `build.bup.jsonl` | Rezept, das das Projekt von Null aufbaut (ohne Dominos, die kommen aus dem Skript) |
| `tools/add_dominoes.py` | Trägt die acht Domino-Verbindungen in die Projektdatei ein, mehrfach ausführbar |
| `docs/iso.png`, `docs/seite.png`, `docs/front.png` | Ansichten aus dem Modell |
| `docs/buche-textur.jpg` | Holzton-Vorlage, aus der die Farbe im Modell stammt |
| `docs/regalstollen-bauhaus.md` | Preis-, Gewichts- und Bestandsliste, Tabellen generiert |
| `docs/regalstollen-bauhaus.csv` | Dieselben Daten maschinenlesbar, eine Zeile je Variante |
| `docs/regalstollen-verfuegbarkeit.csv` | Bestand je Variante und Markt |
| `docs/beschlaege-bauhaus.md` | Die Beschläge der Kreuzung mit Produktlinks, Preisen und Bestand, generiert |
| `docs/beschlaege-bauhaus.csv` | Dieselben Daten maschinenlesbar, eine Zeile je Teil |
| `docs/beschlaege-verfuegbarkeit.csv` | Bestand der Beschläge je Markt |
| `docs/bauanleitung.pdf` | Bauanleitung für die Werkstatt, für A4 ausgedruckt |
| `docs/bauanleitung.typ` | Quelle der Anleitung, mit `typst compile docs/bauanleitung.typ` neu gebaut |
| `tools/refresh_bauhaus.py` | Holt Holz und Beschläge neu (`--refresh` lädt jede Seite und jeden Bestand) |

Öffnen und prüfen:

```sh
benchup open hackbrettstaender.bup
benchup scene hackbrettstaender.bup '{"depth":0}'
benchup call hackbrettstaender.bup check_model '{}'
```

Neu rendern:

```sh
benchup render hackbrettstaender.bup -o docs/iso.png --view iso --size 1600x1200
```

Von Grund auf neu bauen (überschreibt die Datei):

```sh
benchup new hackbrettstaender.bup --force --name "Hackbrettständer"
benchup call hackbrettstaender.bup --batch build.bup.jsonl --brief
python3 tools/add_dominoes.py hackbrettstaender.bup
```

Danach steht die Flächendarstellung wieder auf **Materials**; sie lässt sich nur in der App oder direkt in der Datei als `display.face_style` auf **Shaded** stellen (siehe „Holzton“).

## Annahmen und offene Punkte

- Für die Maße wurde ein Hackbrett von etwa 1000 × 400 mm und eine Spielhöhe von rund 700 mm angenommen. Passt das Instrument nicht, sind Rahmenhöhen und Breiten im Rezept schnell angepasst.
- Die Ecken sind als stumpfer Stoß mit Domino 6 × 40 mm modelliert. Weil das CLI die Verbindung noch nicht anbietet, trägt `tools/add_dominoes.py` sie ein; nach jedem Neubau aus dem Rezept muss das Skript laufen.
- Die Kantenrundung ist **nicht** im Modell: Sobald eine Domino-Tasche im Brett sitzt, wertet BenchUp an diesem Brett keine Fräserprofile mehr aus und meldet es als nicht geschlossenen Körper. Das Modell zeigt die Bretter deshalb mit scharfen Kanten; R3 wird in der Werkstatt gefräst und steht in der Anleitung. An der Kreuzung und an den Stoßfugen bleibt es scharf: Dort läuft die Rundung 60 mm vor der Kreuzung und 12 mm vor jeder Fuge aus. Wer die gerundete Fassung trotzdem sehen will, findet sie in der Git-Historie (`git show a3231ad:hackbrettstaender.bup > /tmp/rund.bup`) – dort sind die Dominos dafür nur als Notiz im Modell.
- Bildtexturen kann BenchUp nicht auf Materialien legen; die Bretter tragen deshalb den aus der Textur entnommenen Farbton statt der Maserung.
- Die getreppten Auflagekerben des Vorbilds sind bewusst nicht übernommen: Das Hackbrett liegt hier flächig auf den beiden oberen Traversen. Wenn du die Kerben willst (zur Fixierung des Bretts oder für zwei Neigungswinkel), können sie als Stufen in die Stiele geschnitten werden.
- Die Fußgehrung ist im Modell nicht enthalten: Die Stiele enden dort rechtwinklig, ihre Ecken reichen 9,5 mm unter die Auflagefläche. Auf der Werkbank werden die unteren Stielenden auf 30° angeschrägt, sodass eine 43 × 22 mm große waagerechte Fläche aufliegt; die Höhe von 693 mm und die Kreuzung bei 325 mm im Modell sind die des fertigen Ständers.
