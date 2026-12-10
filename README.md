# Hackbrettständer

Faltbarer X-Bock für ein Hackbrett, gebaut aus zwei geschlossenen Rechteckrahmen aus Buchen-Leimholz. Alle Teile kommen aus **Regalstollen 2500 × 43 × 19 mm** (Bauhaus, keilgezinkt), es wird nichts anderes Material gebraucht.

Vorbild war das Foto eines Petutschnigg-Ständers: zwei Rahmen, die sich in der Mitte überkreuzen, dort verschraubt sind und sich flach ineinanderlegen lassen.

![Isometrie](docs/iso.png)

## Die Idee

Der Ständer besteht aus genau zwei Rahmen, die gegeneinander geneigt und an ihren Kreuzungspunkten verschraubt sind. Dadurch entsteht in der Seitenansicht ein X, in der Frontansicht liegen beide Rahmen fast deckungsgleich hintereinander.

- **Rahmen A** (hoch, hinten) ist 900 × 800 mm groß und trägt die hintere Auflage.
- **Rahmen B** (flach, vorn) ist 810 × 710 mm groß und trägt die vordere, tiefere Auflage.

Rahmen B ist bewusst so bemessen, dass er in die lichte Öffnung von Rahmen A passt (A innen 814 × 714 mm, B außen 810 × 710 mm). Zum Transport werden die beiden Schrauben gelöst, die Rahmen aufeinandergelegt und das Ganze ist ein flaches Paket von etwa 40 mm Dicke.

Weil die beiden oberen Traversen nicht auf gleicher Höhe liegen (B liegt 78 mm tiefer), liegt das Hackbrett mit etwa 12° nach vorn geneigt auf – so, wie man es spielt.

![Seitenansicht](docs/seite.png)

## Maße

| Größe | Wert |
|---|---|
| Stellmaß (B × T × H) | 900 × 416 × 702 mm |
| Rahmen A außen | 900 × 800 mm |
| Rahmen B außen | 810 × 710 mm |
| Alle Bauteile | 43 × 19 mm |
| Neigung je Rahmen | 30° (Öffnungswinkel 60°) |
| Kreuzungshöhe / Schrauben | 335 mm über dem Boden, 2 × M8 |
| Abstand der beiden Auflagen | 374 mm |
| Neigung der Auflagefläche | ca. 12° (vorn tiefer) |
| Auflagefläche je Traverse | 19 mm breit, 900 bzw. 810 mm lang |

## Holzton

![Buchenoberfläche der Regalstollen](docs/buche-textur.jpg)

Die Bretter sind im Modell in einem warmen Bucheton eingefärbt (RGB 208/168/150), der aus der Oberfläche der Regalstollen entnommen ist – die Textur liegt als `docs/buche-textur.jpg` im Repo. BenchUp kann keine Bildtexturen auf Materialien legen, sondern Flächen nur einfarbig einfärben, deshalb steht der Farbton stellvertretend für die Maserung. Nach dem Ölen wird das Holz etwas kräftiger und röter als im Render.

Damit der Ton in BenchUp auch zu sehen ist, muss die Flächendarstellung (**face style**) auf **Shaded** stehen. In der Voreinstellung **Materials** färbt BenchUp die Flächen nach ihrem Material; das selbst angelegte Stollen-Material hat keine eigene Farbe und erscheint dann als violetter Platzhalter. Die Einstellung lässt sich nicht über das Rezept setzen, sondern nur in der App oder direkt als `display.face_style` in der `.bup`-Datei.

## Zuschnitt

Acht Teile, fertig auf Länge. Die Überblattungen werden aus dem vorhandenen Querschnitt geschnitten, es kommt keine Zugabe dazu.

| Teil | Länge | Stück |
|---|---|---|
| Rahmen A, Traverse oben/unten | 900 mm | 2 |
| Rahmen A, Stiel links/rechts | 800 mm | 2 |
| Rahmen B, Traverse oben/unten | 810 mm | 2 |
| Rahmen B, Stiel links/rechts | 710 mm | 2 |

Das reicht aus **drei Stollen à 2,5 m**:

- Stollen 1: 900 + 810 + 710 = 2420 mm
- Stollen 2: 900 + 800 + 710 = 2410 mm
- Stollen 3: 800 + 810 = 1610 mm

## Bau

1. **Rahmen A und B je als Rechteck verleimen.** Die vier Ecken sind Überblattungen (Half-Lap) von 43 × 43 mm, jeder Schenkel behält die halbe Dicke, also 9,5 mm. Alle Außenflächen werden dabei bündig. Reihenfolge: erst anreißen, dann mit der Handkreissäge oder auf der Tischfräse ausnehmen, trocken zusammenstecken und prüfen.
2. **Füße anschrägen.** Weil die Rahmen später mit 30° Neigung stehen, liegt die Unterseite der unteren Traverse sonst nur auf einer Kante auf. Die Unterseite an beiden Enden um 30° anschrägen (maximal 9,5 mm), sodass sie waagerecht auf dem Boden steht.
3. **Kreuzung bohren.** Beide Rahmen wie in der Zeichnung aufstellen: Auflagen 374 mm auseinander, Kreuzung 335 mm hoch, Rahmen B mittig in A. An den beiden Kreuzungspunkten je ein Ø 8,5-mm-Loch quer durch beide Stiele bohren. Die Stiele liegen dort 2 mm nebeneinander; die Schraube zieht sie zusammen.
4. **Verschrauben.** M8-Schraube, ca. 110 mm lang, mit Unterlegscheiben und Flügelmutter. Zwei Schrauben halten den Öffnungswinkel fest.
5. **Öffnung begrenzen.** Ein Gurt oder eine Kette zwischen den beiden unteren Traversen verhindert, dass der Ständer weiter aufklappt und wegrutscht. Beim Vorbild ist genau das die rote Schnur.
6. **Oberfläche.** Schliff 120/180/240, danach Hartöl oder Wachs – Buche-Leimholz dunkelt stark nach, das ist bei einem Ständer aus dem Baumarkt normal.

## Klappen

Beide Schrauben lösen, Rahmen B aus der Kreuzung herausdrehen und in die Öffnung von Rahmen A legen. Die beiden Rahmen liegen dann ineinander, das Paket ist etwa 40 mm dick. Flügelmuttern statt normaler Muttern sparen beim Auf- und Abbau das Werkzeug.

## Anpassen

Alle Maße stehen im Rezept `build.bup.jsonl`; wer etwas ändern will, ändert dort und baut die Datei neu (siehe unten). Die wichtigsten Stellschrauben:

- **Brettbreite:** Rahmen A etwa 100 mm schmaler wählen als das Instrument, damit es seitlich nicht übersteht.
- **Neigung der Rahmen:** 30° je Seite ergeben eine gutmütige Standfläche. Weniger Neigung macht den Ständer tiefer im X, aber flacher im Stand.
- **Neigung des Bretts:** hängt an der Höhendifferenz der beiden Auflagen. Rahmen B um 10 mm höher setzt die Neigung um etwa 1,5° zurück.
- **Auflagenabstand:** folgt aus Neigung und Kreuzungshöhe; 374 mm passt für ein Hackbrett von etwa 40 cm Tiefe.

## Dateien

| Datei | Inhalt |
|---|---|
| `hackbrettstaender.bup` | BenchUp-Projekt mit beiden Rahmen, Zapfen, Maßen und Notizen |
| `build.bup.jsonl` | Rezept, das das Projekt von Null aufbaut |
| `docs/iso.png`, `docs/seite.png`, `docs/front.png` | Ansichten aus dem Modell |
| `docs/buche-textur.jpg` | Holzton-Vorlage, aus der die Farbe im Modell stammt |
| `docs/referenz-petutschnigg.jpg` | Vorbildfoto |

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
```

## Annahmen und offene Punkte

- Für die Maße wurde ein Hackbrett von etwa 1000 × 400 mm und eine Spielhöhe von rund 700 mm angenommen. Passt das Instrument nicht, sind Rahmenhöhen und Breiten im Rezept schnell angepasst.
- Schrauben, Gurt und Filzgleiter sind nicht modelliert, weil BenchUp keine Verbindungselemente kennt. Sie stehen als Notiz im Modell.
- Bildtexturen kann BenchUp nicht auf Materialien legen; die Bretter tragen deshalb den aus der Textur entnommenen Farbton statt der Maserung.
- Die getreppten Auflagekerben des Vorbilds sind bewusst nicht übernommen: Das Hackbrett liegt hier flächig auf den beiden oberen Traversen. Wenn du die Kerben willst (zur Fixierung des Bretts oder für zwei Neigungswinkel), können sie als Stufen in die Stiele geschnitten werden.
- Die Fußanschrägung ist im Modell nicht enthalten; die Rahmen stehen dort auf ihrer Unterkante. Auf der Werkbank gehört der 30°-Schnitt an die Unterseite der unteren Traversen.
