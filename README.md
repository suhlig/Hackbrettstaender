# Hackbrettständer

Faltbarer X-Bock für ein Hackbrett, gebaut aus zwei geschlossenen Rechteckrahmen aus Buchen-Leimholz. Alle Teile kommen aus **Regalstollen 2500 × 43 × 19 mm** (Bauhaus, keilgezinkt), es wird nichts anderes Material gebraucht.

Vorbild war ein Ständer von Petutschnigg: zwei Rahmen, die sich in der Mitte überkreuzen, dort verschraubt sind und sich flach ineinanderlegen lassen.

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
| Eckverbindung | 8 × Domino 6 × 40 mm, je 20 mm in beiden Teilen |
| Neigung je Rahmen | 30° (Öffnungswinkel 60°) |
| Kreuzungshöhe / Schrauben | 335 mm über dem Boden, 2 × Gewindestange M8 mit Stoppmutter |
| Abstand der beiden Auflagen | 374 mm |
| Neigung der Auflagefläche | ca. 12° (vorn tiefer) |
| Auflagefläche je Traverse | 19 mm breit, 900 bzw. 810 mm lang |

## Holzton

![Buchenoberfläche der Regalstollen](docs/buche-textur.jpg)

Die Bretter sind im Modell in einem warmen Bucheton eingefärbt (RGB 208/168/150), der aus der Oberfläche der Regalstollen entnommen ist – die Textur liegt als `docs/buche-textur.jpg` im Repo. BenchUp kann keine Bildtexturen auf Materialien legen, sondern Flächen nur einfarbig einfärben, deshalb steht der Farbton stellvertretend für die Maserung. Nach dem Ölen wird das Holz etwas kräftiger und röter als im Render.

Damit der Ton in BenchUp auch zu sehen ist, muss die Flächendarstellung (**face style**) auf **Shaded** stehen. In der Voreinstellung **Materials** färbt BenchUp die Flächen nach ihrem Material; das selbst angelegte Stollen-Material hat keine eigene Farbe und erscheint dann als violetter Platzhalter. Die Einstellung lässt sich nicht über das Rezept setzen, sondern nur in der App oder direkt als `display.face_style` in der `.bup`-Datei.

## Zuschnitt

Acht Teile, fertig auf Länge. Die Traversen laufen über die volle Rahmenbreite, die Stiele stoßen stumpf dagegen; die Dominos kommen als Verbindungsmittel dazu, am Holz braucht es keine Zugabe.

| Teil | Länge | Stück |
|---|---|---|
| Rahmen A, Traverse oben/unten | 900 mm | 2 |
| Rahmen A, Stiel links/rechts | 714 mm | 2 |
| Rahmen B, Traverse oben/unten | 810 mm | 2 |
| Rahmen B, Stiel links/rechts | 624 mm | 2 |

Die Stiele sind um die beiden Traversenstärken von 43 mm kürzer als die Rahmenhöhe, weil sie jetzt zwischen den Traversen sitzen statt mit ihnen überblattet zu sein: 800 − 86 = 714 und 710 − 86 = 624 mm.

Das reicht aus **drei Stollen à 2,5 m**:

- Stollen 1: 900 + 810 + 624 = 2334 mm
- Stollen 2: 900 + 714 + 624 = 2238 mm
- Stollen 3: 714 + 810 = 1524 mm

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

Der Domino steht in der Rahmenebene, also in Längsrichtung des Stiels, und geht je 20 mm in beide Teile: in die Stirnfläche des Stiels und von der Traverse deren 43 mm Höhe hinauf, sodass darunter 23 mm stehen bleiben. Quer liegt er mittig: 6 mm in der 19-mm-Dicke (6,5 mm Fleisch je Seite) und mittig in der 43-mm-Breite (11,5 mm Rand je Seite). In der Traverse sitzt der Schlitz damit 11,5 mm vom Traversenende, weil die Außenkante des Stiels bündig mit diesem Ende liegt. An der Kreuzung bleibt es bei den zwei M8-Bolzen: Dort würde ein Domino das Falten verhindern.

1. **Rahmen A und B je als Rechteck verleimen.** Anreißen, fräsen, trocken zusammenstecken und prüfen: Die Mittellinie des Stiels liegt 21,5 mm von seiner Außenkante, und diese Kante ist die Bezugskante für das Traversenende. Je Ecke einen der beiden Schlitze auf „breit“ fräsen, damit die Ecke ohne Zwang zusammenrutscht. Beim Verleimen die Diagonalen kontrollieren – Rahmen A 1204 mm, Rahmen B 1077 mm –, denn ein Stoß mit Domino richtet sich nicht von selbst aus, und ein einmal verzogener Rahmen bleibt verzogen. Kleber: D3-Leim, ein Buche-Domino hält in Buche sehr gut.
2. **Füße anschrägen.** Weil die Rahmen später mit 30° Neigung stehen, liegt die Unterseite der unteren Traverse sonst nur auf einer Kante auf. Die Unterseite an beiden Enden um 30° anschrägen (maximal 9,5 mm), sodass sie waagerecht auf dem Boden steht.
3. **Kreuzung bohren.** Beide Rahmen wie in der Zeichnung aufstellen: Auflagen 374 mm auseinander, Kreuzung 335 mm hoch, Rahmen B mittig in A. An den beiden Kreuzungspunkten je ein Ø 8,5-mm-Loch quer durch beide Stiele bohren. Die Stiele liegen dort 2 mm nebeneinander; in diesen Spalt kommt später die Kunststoffscheibe.
4. **Verschrauben.** Durch beide Kreuzungen je eine Gewindestange M8 stecken: in den 2-mm-Spalt zwischen den Stielen eine Kunststoffscheibe, außen je eine Unterlegscheibe, dann die Stoppmutter. Die Muttern so einstellen, dass sich die Rahmen gerade noch von Hand drehen – die Kunststoffscheibe ist die Gleitfläche. Danach wird nichts mehr nachgestellt.
5. **Öffnung begrenzen.** Ein Gurt oder eine Kette zwischen den beiden unteren Traversen verhindert, dass der Ständer weiter aufklappt und wegrutscht. Beim Vorbild ist genau das die rote Schnur.
6. **Oberfläche.** Schliff 120/180/240, danach Hartöl oder Wachs – Buche-Leimholz dunkelt stark nach, das ist bei einem Ständer aus dem Baumarkt normal.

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
| `hackbrettstaender.bup` | BenchUp-Projekt mit beiden Rahmen, Maßen und Notizen |
| `build.bup.jsonl` | Rezept, das das Projekt von Null aufbaut |
| `docs/iso.png`, `docs/seite.png`, `docs/front.png` | Ansichten aus dem Modell |
| `docs/buche-textur.jpg` | Holzton-Vorlage, aus der die Farbe im Modell stammt |
| `docs/regalstollen-bauhaus.md` | Preis-, Gewichts- und Bestandsliste, Tabellen generiert |
| `docs/regalstollen-bauhaus.csv` | Dieselben Daten maschinenlesbar, eine Zeile je Variante |
| `docs/regalstollen-verfuegbarkeit.csv` | Bestand je Variante und Markt |
| `docs/beschlaege-bauhaus.md` | Die Beschläge der Kreuzung mit Produktlinks, Preisen und Bestand, generiert |
| `docs/beschlaege-bauhaus.csv` | Dieselben Daten maschinenlesbar, eine Zeile je Teil |
| `docs/beschlaege-verfuegbarkeit.csv` | Bestand der Beschläge je Markt |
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
```

## Annahmen und offene Punkte

- Für die Maße wurde ein Hackbrett von etwa 1000 × 400 mm und eine Spielhöhe von rund 700 mm angenommen. Passt das Instrument nicht, sind Rahmenhöhen und Breiten im Rezept schnell angepasst.
- Schrauben, Dominos, Gurt und Filzgleiter sind nicht modelliert: BenchUp schneidet Verbindungen nur aus zwei sich überlappenden Brettern und kennt keine losen Verbindungsmittel. Die Ecken sind deshalb als stumpfer Stoß gezeichnet, Lage und Größe der Dominos stehen als Notiz im Modell.
- Bildtexturen kann BenchUp nicht auf Materialien legen; die Bretter tragen deshalb den aus der Textur entnommenen Farbton statt der Maserung.
- Die getreppten Auflagekerben des Vorbilds sind bewusst nicht übernommen: Das Hackbrett liegt hier flächig auf den beiden oberen Traversen. Wenn du die Kerben willst (zur Fixierung des Bretts oder für zwei Neigungswinkel), können sie als Stufen in die Stiele geschnitten werden.
- Die Fußanschrägung ist im Modell nicht enthalten; die Rahmen stehen dort auf ihrer Unterkante. Auf der Werkbank gehört der 30°-Schnitt an die Unterseite der unteren Traversen.
