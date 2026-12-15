# Hackbrettständer

Faltbarer X-Bock für ein Hackbrett, gebaut aus zwei geschlossenen Rechteckrahmen aus Buchen-Leimholz. Gekauft werden **Regalstollen 2500 × 43 × 19 mm** (Bauhaus, keilgezinkt) und auf **40 × 18 mm** gehobelt, damit alle Teile maßhaltig sind; anderes Material wird nicht gebraucht.

Vorbild war ein Ständer von Petutschnigg: zwei Rahmen, die sich in der Mitte überkreuzen, dort verschraubt sind und sich flach ineinanderlegen lassen.

![Isometrie](docs/iso.png)

## Die Idee

Der Ständer besteht aus genau zwei Rahmen, die gegeneinander geneigt und an ihren Kreuzungspunkten verschraubt sind. Dadurch entsteht in der Seitenansicht ein X, in der Frontansicht liegen beide Rahmen fast deckungsgleich hintereinander.

- **Rahmen A** (hinten, schmaler und höher) ist 400 × 865 mm groß und trägt die hintere Auflage.
- **Rahmen B** (vorn, breiter und tiefer) ist 484 × 823 mm groß und trägt die vordere, tiefere Auflage auf zwei Klötzen.

Rahmen A ist schmaler als B (400 gegen 484 mm), damit er sich beim Zusammenklappen in die Öffnung von B drehen lässt; an der Kreuzung stehen die Holme 2 mm auseinander, sodass die Kunststoffscheibe dazwischen Platz hat. Zum Transport werden die Rahmen um die beiden Bolzen zusammengeklappt und liegen dann als Paket von etwa 38 mm Dicke übereinander.

Die vordere Auflage (Klotz-Oberkante) liegt 710 mm, die hintere 800 mm über dem Boden, beide 320 mm auseinander. Damit liegt das Hackbrett mit etwa 15,7° nach vorn geneigt auf – so, wie man es spielt.

![Seitenansicht](docs/seite.png)

## Maße

| Größe | Wert |
|---|---|
| Stellmaß (B × T × H) | 484 × 369 × 803 mm |
| Rahmen A (hinten) außen | 400 × 865 mm |
| Rahmen B (vorn) außen | 484 × 823 mm |
| Alle Bauteile | 40 × 18 mm (aus 43 × 19 gehobelt) |
| Eckverbindung | 8 × Domino 6 × 40 mm, je 20 mm in beiden Teilen |
| Neigung der Rahmen | vorn 24,3°, hinten 21,8° (Sägeblatt 24°/22°, Öffnung etwa 46°) |
| Kreuzung / Schrauben | 353 mm über dem Boden, 2 × Gewindestange M8 mit Stoppmutter |
| Auflagen | vorn 710 mm, hinten 800 mm, 320 mm auseinander |
| Neigung der Auflagefläche | ca. 15,7° (vorn tiefer) |
| Vordere Auflage | 2 Klötze 40 × 40 × 18, innen unter der oberen Traverse, Oberkante 710 mm |
| Füße | die unteren Holmenden, vorn 24° / hinten 22° gesägt (Rahmenneigung 24,3°/21,8°), Auflage etwa 40 × 20 mm |
| Untere Streben | Rahmen B UK 80 mm über dem Fuß; Rahmen A UK 136 mm über dem Fuß (im Ständer 120 mm über dem Boden) |
| Standfläche | rund 370 mm tief, vier Füße |
| Kanten | Nach dem Verleimen R3 gerundet; 12 mm beiderseits jeder Fuge und 60 mm um die Kreuzung scharf (abkleben) |
| Öffnung begrenzen | Kette mit Haken, in Gliedern verstellbar |

## Holzton

![Buchenoberfläche der Regalstollen](docs/buche-textur.jpg)

Die Bretter sind im Modell in einem warmen Bucheton eingefärbt (RGB 208/168/150), der aus der Oberfläche der Regalstollen entnommen ist – die Textur liegt als `docs/buche-textur.jpg` im Repo. BenchUp kann keine Bildtexturen auf Materialien legen, sondern Flächen nur einfarbig einfärben, deshalb steht der Farbton stellvertretend für die Maserung. Nach dem Ölen wird das Holz etwas kräftiger und röter als im Render.

Damit der Ton in BenchUp auch zu sehen ist, muss die Flächendarstellung (**face style**) auf **Shaded** stehen. In der Voreinstellung **Materials** färbt BenchUp die Flächen nach ihrem Material; das selbst angelegte Stollen-Material hat keine eigene Farbe und erscheint dann als violetter Platzhalter. Die Einstellung lässt sich nicht über das Rezept setzen, sondern nur in der App oder direkt als `display.face_style` in der `.bup`-Datei.

## Zuschnitt

Acht Teile plus zwei Klötze, fertig auf Länge. Die obere Traverse läuft über die volle Rahmenbreite, die Holme stehen von ihr bis zum Boden; die untere Strebe sitzt zwischen den Holmen. Rahmen A steht unten vorn; seine Strebe lässt im Ständer 120 mm Platz über dem Boden (136 mm über dem Fuß), damit die Füße darunter passen. Rahmen B steht unten hinten; seine Strebe sitzt 80 mm über dem Fuß.

| Teil | Länge | Stück |
|---|---|---|
| Rahmen A, Traverse oben | 400 mm | 1 |
| Rahmen A, Riegel unten (zwischen den Holmen) | 320 mm | 1 |
| Rahmen A, Holm links/rechts | 825 mm | 2 |
| Rahmen B, Traverse oben | 484 mm | 1 |
| Rahmen B, Riegel unten (zwischen den Holmen) | 404 mm | 1 |
| Rahmen B, Holm links/rechts | 783 mm | 2 |
| Klötze (aus demselben Stollen) | 40 × 40 mm | 2 |

Die Holme reichen vom Boden bis zur oberen Traverse und sind um deren Breite kürzer als die Rahmenhöhe: 865 − 40 = 825 und 823 − 40 = 783 mm. Die unteren Streben sitzen zwischen ihnen: 400 − 80 = 320 und 484 − 80 = 404 mm. Die Strebe von Rahmen B sitzt 80 mm über dem Fuß; die von Rahmen A 136 mm über dem Fuß, im aufgestellten Ständer also 120 mm über dem Boden (Rahmen A steht unten vorn).

Die Tabelle nennt Fertigmaße, gemessen an der kurzen Seite der Gehrung. Geschnitten wird mit geneigtem Sägeblatt direkt auf dieses Maß – vorn 24°, hinten 22° (Abschnitt 5 der Bauanleitung). Bis zur langen Gehrungskante braucht ein Holmende am Stollen 8 bzw. 7 mm mehr, daher die 791 und 832 mm in der Aufteilung unten. Das Modell gibt den Holmen 0,2 mm und den unteren Streben 0,7 mm Überdeckung je Seite, weil BenchUp eine Verbindung nur aus zwei sich überlappenden Brettern schneiden kann; geschnitten wird nach der Tabelle, die Überdeckung verschwindet in der Fuge.

Das reicht aus **drei Stollen à 2,5 m** (jeweils erst ein Ende putzen):

- Stollen 1: 484 + 404 + 791 (Holm B, 783 + 8 mm Gehrung) = 1679 mm
- Stollen 2: 400 + 320 + 791 (Holm B) = 1511 mm
- Stollen 3: 832 + 832 (Holme A, 825 + 7 mm Gehrung) + 2 × 40 (Klötze) = 1744 mm

Drei Stollen à 5,60 € sind **16,80 €** Holz (eingekauft rund 4,1 kg). Preise, Gewichte und der Bestand in den Märkten im Umkreis stehen in `docs/regalstollen-bauhaus.md`; die Tabellen dort werden von `tools/refresh_bauhaus.py` aus den Produktseiten erzeugt.

## Beschläge

Zwei Bolzen halten den Ständer zusammen, je einer pro Kreuzung. Sie werden einmal eingestellt und bleiben dann: Beim Auf- und Abbau wird nichts gelöst, die Rahmen drehen sich um die Bolzen. Nichts davon muss festgezogen werden, die Stoppmutter hält die Einstellung.

| Teil | Größe | Stück je Ständer |
|---|---|---|
| Gewindestange, auf 110 mm gekürzt | M8, verzinkt | 2 |
| Kunststoffscheibe in den 2-mm-Spalt | 17 × 8,4 mm | 2 |
| Unterlegscheibe außen | 25 × 8,4 mm | 4 |
| Stoppmutter | M8, DIN 985 | 4 |

Die Gewindestange liegt bei Bauhaus als Meterware (1 m, Art. 24579829); daraus werden neun Bolzen, also vier Ständer. Scheiben und Muttern gibt es nur im Gebinde (Art. 10776932, 10826693, 30585133). Je Ständer sind das rund 2,50 € Beschläge. Preise, Gewichte, die vollständigen Produktlinks der passenden Varianten und der Bestand je Markt stehen in `docs/beschlaege-bauhaus.md`.

Der Bolzen läuft waagerecht durch 40 mm Holm A, den 2-mm-Spalt und 40 mm Holm B, also durch 82 mm Holz. Die Kunststoffscheibe mit 17 mm sitzt im 2-mm-Spalt; der Spalt ist 18 mm tief, also bleibt 0,5 mm Luft je Seite. Die Unterlegscheibe mit 25 mm steht seitlich über die 18-mm-Kante – das ist unkritisch, Bauhaus führt in der 8,4-mm-Reihe aber keine kleinere. Wer es bündig will, nimmt DIN-125-Scheiben (16 mm) vom Schraubenhändler.

### Schlossschrauben: geprüft, nicht empfohlen

Eine Schlossschraube wäre die naheliegende Alternative, weil ihr Kopf das Verdrehen übernimmt und die Mutter nur noch die Einstellung halten müsste. Von der Länge her ginge sie jetzt auf: 82 mm Holz, Mutter (8 mm) und zwei Scheiben (1–2 mm) sind rund 92 mm, bei **M8 × 100** (Art. 23660289, 1,12 €/Stück) blieben etwa 8 mm Reserve. Dagegen spricht der Vierkant unter dem Kopf: Er ist 8 mm breit und füllt den 2-mm-Spalt, sodass die Rahmen auf Metall statt auf der Kunststoffscheibe reiben. Außerdem liegt 8 × 100 mm derzeit in keinem Markt im 50-km-Radius. Es bleibt bei der Stange.

### Einkaufsliste

`docs/einkaufsliste.pdf` ist die Seite zum Mitnehmen für einen Marktbesuch: die drei Stollen, die vier Beschlagposten mit Artikelnummern und Packungsgrößen, Kette, Haken und Ösen, dazu eine Liste dessen, was nur aus dem Werkstattbestand zu prüfen ist. Die Stoppmuttern führt Reutlingen nicht; das Blatt sagt, dass sie zu bestellen sind und was stattdessen im Regal liegt. Mengen und Artikelnummern stammen aus dem Modell und den beiden Bauhaus-Listen, Preis und Marktbestand aus dem Online-Abruf; `make einkauf` baut die Seite neu.

## Zeichnung und Kalkulation für den Kunden

`docs/kundenzeichnung.pdf` enthält die beiden Rahmen in ihrer Ebene, bemaßt im Maßstab 1:6, die Stückliste, die Beschläge und die Materialkosten. Die Zeichnungen sind `docs/rahmen-a.svg` und `docs/rahmen-b.svg`; erzeugt werden sie zusammen mit `docs/kunden-daten.typ` von `tools/make_kundenunterlagen.py` aus denselben Kennzahlen wie das Modell (`tools/build_model.py`) und den vorhandenen Bauhaus-Listen. `make kunden` baut alles neu.

`docs/aufriss-1zu1.pdf` ist der 1:1-Aufriss der Seitenansicht (X-Bock) für die Werkstatt: 16 A4-Kacheln in einem 4 × 4-Raster mit 16 mm Überlappung, Kachelnummern, grünen Passkreuzen und einem 200-mm-Kontrollmaß, dazu ein Übersichtsblatt mit Kachelplan und Hinweisen. Gedruckt wird auf A4 mit 100 % / „Tatsächliche Größe“; die Kacheln werden an der gestrichelten Trimmlinie auf 184 × 256 mm beschnitten und an den Passkreuzen deckungsgleich übereinandergelegt. Die Geometrie entspricht der Vorlage `tmp/hackbrettstaender-seite.svg`; erzeugt wird das PDF von `tools/make_aufriss.py` (SVGs und Typst-Datei) und `typst`. `make aufriss` baut es neu.

| Aufgabe | BenchUp | Wo es für das Kundendokument herkommt |
|---|---|---|
| Stückliste | `get_cut_list` gruppiert gleiche Teile und zählt sie; die Längen enthalten die Überdeckung der Verbindungen (A Holm 825,4 statt 825 mm, untere Streben 405,4/321,4 statt 404/320 mm) | Fertigmaße aus `tools/build_model.py` |
| 2D-Zeichnung | keine bemaßten Einzelzeichnungen; `render` liefert nur PNG-Ansichten des ganzen Modells | `tools/make_kundenunterlagen.py` zeichnet die Rahmen in ihrer Ebene als SVG |
| Kosten | Die App hat eine **Time-&-Cost-Estimates**-Ansicht und rechnet einen Preis, wenn dort Materialpreise und Stundsätze hinterlegt sind; diese Sätze stehen nicht im Projekt. `get_estimate` (CLI/MCP) liefert nur Zeit und Holzliste, keine Kosten. | Holz und Beschläge aus `docs/regalstollen-bauhaus.csv` und `docs/beschlaege-bauhaus.csv`, Verbrauch als Pauschale |

Mit dem eingerichteten Materialkatalog zeigt das Panel **11,20 € (partial)** für zwei Stollen, **1 h 12 min** Arbeit und **24 h 0 min** Trocknung (acht Dominos, Schleifen 120/180/240, eine Ölschicht). „partial“ heißt, dass Beschläge und Verbrauchsmaterial nicht im Modell stehen. Die Kundenkalkulation nutzt die belegten Bauhaus-Preise und rechnet drei Stollen, damit sie reproduzierbar bleibt.

Die Zeit steht getrennt im Dokument: 9,5 h bisher erfasst, ca. 8 h Fertigung als Erfahrungswert und eine Modellschätzung von 1,2 h Arbeit plus 24 h Trocknung für acht Dominos, drei Schleifgänge (120/180/240) und eine Ölschicht. Sie wird nicht in Geld umgerechnet. Die Materialkosten sind 16,80 € Holz, 2,47 € Beschläge und 12,00 € Verbrauchspauschale, zusammen 31,27 € (Preisstand 12.12.2026; der Verbrauch ist eine Annahme, kein belegter Preis). Die Kundenschätzung ist nach der Rundungsregel auf **35 €** aufgerundet – immer nach oben, damit der Voranschlag die Einzelposten nicht unterschreitet; die Einzelposten bleiben die belegten Preise. Aufgerundet wird unter 50 € auf 5 €, unter 100 € auf 10 €, unter 500 € auf 50 €, darüber auf 100 € usw. Die Beschläge sind anteilig aus den Gebinden gerechnet; bei einem einzelnen Ständer kosten die Gebinde zusammen mehr.

Die Oberfläche ist im Modell gesetzt: beide Rahmen werden mit 120/180/240 geschliffen und einmal mit Holzöl behandelt (1 Schicht, 24 h Trocknung). `tools/set_finish.py` trägt sie nach einem Neuaufbau wieder ein.

Die PDFs setzen IBM Plex Sans (Text und Zeichnungen) und IBM Plex Mono (Fußzeile) voraus. Beide müssen installiert sein; sonst fällt Typst auf Ersatzschriften zurück. Kopf- und Fußzeile stehen in `docs/vorlagen/briefkopf.typ`; beide PDFs importieren sie.

### BenchUp-App: Material, Preise und Leim

Die App-Preise sind Geräte-Einstellungen, keine Projektdaten. `get_estimate` (CLI/MCP) liefert deshalb nur Zeit und Holzliste; der Materialkatalog, das Finish-Produkt und der Leim werden in der App gesetzt. Nach einem Neuaufbau aus dem Rezept sind sie nicht automatisch wieder da:

- **Settings → Material:** Currency EUR; Holzstollen 18 × 40 × 2500 mm, 5,60 €/Stück; Finish-Produkt Holzöl mit Gebindepreis und Reichweite (m² pro Gebinde pro Anstrich).
- **Material zuweisen:** beide Rahmen auswählen → Inspector → Materials → den Katalog-Stollen wählen, nicht „Project material“. Ohne diese Zuordnung zählt die App keine Holzfläche und keinen Preis.
- **Leim:** beide Rahmen auswählen → Tools → Glue Selected Contact Surfaces. Das Leimwerkzeug gibt es nur in der App, nicht im CLI/MCP.
- **Zuschnitt:** Das Panel rechnet 2 Stollen (11,20 €), weil die Gehrungszugabe nicht im Modell ist. Für die Werkstatt und das Kundendokument gelten 3 Stollen (16,80 €).

`tools/set_finish.py` ist der einzige Teil davon, der im Build steckt. Materialzuordnung und Leim sind App-Änderungen und überleben `make` nicht; für das Kundendokument sind sie nicht nötig.

Offene BenchUp-Feature-Requests dazu: [#39 Leim im CLI/MCP](https://github.com/zerobuck3d/benchup/issues/39), [#40 Materialkatalog und Preiszuordnung](https://github.com/zerobuck3d/benchup/issues/40), [#41 Rohmaß-/Gehrungszugabe im Zuschnitt](https://github.com/zerobuck3d/benchup/issues/41).

## Bau

Jede der acht Ecken ist ein stumpfer Stoß mit einem **Domino 6 × 40 mm**. Für 40 × 18 mm Buchenleimholz ist das die passende Verbindung: 6 mm sind ein Drittel der 18 mm Dicke, und der Stoß behält den vollen Querschnitt. Eine Überblattung würde die Ecke genau dort auf 9 mm halbieren, wo das größte Moment sitzt. Getragen wird der Stoß ohnehin auf Druck – der Holm steht unter der Traverse –, der Domino hält die Ecke in Form und nimmt die Kräfte aus Aufstellen, Anlehnen und Rangieren.

Der Domino steht in der Rahmenebene und geht je 20 mm in beide Teile. Quer liegt er mittig in der 18-mm-Dicke, also 6 mm Fleisch je Seite. In der 40-mm-Richtung liegt er ebenfalls mittig, mit der Mittellinie 20 mm von jeder Kante: an den oberen Ecken heißt das 20 mm vom Traversenende (Schlitzkante 10 mm), an den unteren 20 mm über der Unterkante der Strebe, also hinten 156 mm und vorn 100 mm über dem Fuß. An der Kreuzung bleibt es bei den zwei M8-Bolzen: Dort würde ein Domino das Falten verhindern.

Die acht Verbindungen sind im Modell als echte Holzerbindung enthalten (`Domino`, Tasche 20 × 6 mm, 20 mm tief, 0,1 mm Spiel), nicht nur als Notiz. Die BenchUp-App bietet die Verbindung an, das CLI noch nicht: `tools/add_dominoes.py` schreibt sie deshalb direkt in die Projektdatei (siehe „Von Grund auf neu bauen“).

Die vollständige Anleitung – Reihenfolge, Maschineneinstellungen, Anreißmaße, Prüfpunkte und Fehlersuche – steht als **`docs/bauanleitung.pdf`** zum Ausdrucken bereit, die Typst-Quelle liegt daneben in `docs/bauanleitung.typ`.

### Etiketten für die gesägten Teile

BenchUp legt unter `Tools → Print Workshop Labels…` ein Etikett je Teil an, aber immer auf A4; eine Seitengröße lässt sich dort nicht einstellen. Der Thermoking ist ein Zijiang ZJ-58 mit 58-mm-Rolle und kennt nur 57,86 mm Breite – der A4-Export passt dort nicht.

`make etiketten` baut deshalb `docs/etiketten.pdf` selbst: eine Seite je Bauteil, 57,86 × 64,21 mm, die Standardseite des Druckertreibers (nutzbar sind 48 mm in der Breite). Auf jedem der zehn Etiketten stehen Rahmen, Teil, Fertigmaß, Querschnitt und – bei den Holmen – der Sägeblattwinkel für die Fußgehrung. Die Fußzeile nennt den Namen aus dem BenchUp-Outliner, zum Beispiel „B Holm rechts“; damit findest du das Teil auch dann im Modell, wenn du nur das Etikett in der Hand hast. Die Daten kommen aus `tools/make_etiketten.py`, also aus denselben Kennzahlen wie Modell und Kundenunterlagen. Alle Schriften sind schwarz und mindestens 7 pt groß: Der Drucker arbeitet mit 203 dpi und kann kein Grau, kleine Grade und helle Töne zerfallen in einzelne Punkte – deshalb ist auch die Fußzeile so gesetzt und nicht als feine graue Zeile.

`docs/etiketten-legende.pdf` zeigt ein Etikett in Originalgröße mit nummerierten Erklärungen, die Schritte zum Nachschlagen des Namens in BenchUp und die Zuordnung aller zehn Etiketten zu den Outliner-Namen. Die Legende ist für A4 gedacht; das Etikettenlayout teilen sich beide Dokumente über `docs/vorlagen/etikett.typ`.

`make etiketten-drucken` schickt das PDF mit `print-scaling=none` direkt an den Thermoking. Wer über den Druckdialog geht, wählt die Seitengröße „57,86 × 64,21 mm“ und „tatsächliche Größe“ (100 %), damit nichts beschnitten oder verkleinert wird. Für eine andere Rolle stehen die Maße oben in `docs/vorlagen/etikett.typ`.

## Klappen

Rahmen A um die beiden Bolzen in die Öffnung von Rahmen B drehen. Es wird nichts gelöst: Die Bolzen bleiben, wo sie sind, Werkzeug braucht nur der Aufbau der Rahmen selbst. Die beiden Rahmen liegen dann ineinander, das Paket ist etwa 38 mm dick.

## Anpassen

Alle Maße rechnet `tools/build_model.py` aus wenigen Kennzahlen und schreibt daraus das Rezept `build.bup.jsonl`; wer etwas ändern will, ändert die Konstanten oben im Skript und baut die Datei neu (siehe unten). Die wichtigsten Stellschrauben:

- **Auflagen:** `AUFLAGE_VORN`, `AUFLAGE_HINTEN` und `AUFLAGE_ABSTAND` legen die drei Kernmaße fest; Neigung, Kreuzungshöhe und Standflächentiefe folgen daraus.
- **Standfläche:** `STAND_BREITE` ist die äußere Breite der Standfläche und zugleich die Außenbreite von Rahmen B; Rahmen A bleibt schmaler, damit er hineinklappt. `STAND_TIEFE` ist die äußere Fußspannweite auf dem Boden (nicht die 369 mm Gesamttiefe des Stellmaßes).
- **Seitenansicht koppeln:** `SEITENVORGABE` wählt, welches der vier gekoppelten Maße vorgegeben wird: `"stand_tiefe"` (`STAND_TIEFE`), `"loch_hoehe"` (`LOCH_HOEHE`), `"loch_abstand_vorn"` (`LOCH_ABSTAND_VORN`) oder `"loch_abstand_hinten"` (`LOCH_ABSTAND_HINTEN`). Die anderen drei und der Fußversatz folgen automatisch. Füße weiter außen bedeuten flachere Rahmen, höhere Kreuzung/Bohrung und längere Lochabstände; Rahmenhöhen, Sägeblattwinkel, lokale Riegelunterkanten und die 60-mm-Kreuzungszone ändern sich mit. Die 386/381 mm im Aufriss sind gerundet; das Modell rechnet mit den exakten Winkeln etwa 387/380 mm.
- **Fußraum:** `RIEGEL_LICHT_VORN` setzt die lichte Höhe unter der unteren Strebe von Rahmen A (unten vorn; Standard 120 mm über dem Boden). Die Strebe von Rahmen B bleibt bei `RIEGEL_UNTEN_HOEHE` (80 mm über dem Fuß).
- **Brettbreite:** Rahmen B etwa 80–100 mm schmaler wählen als das Instrument, damit es seitlich nicht übersteht.
- **Material:** `MATERIAL_STAERKE` und `MATERIAL_BREITE` (fertig gehobelt) sowie `RAHMEN_HINTEN_BREITE`.

## Dateien

| Datei | Inhalt |
|---|---|
| `hackbrettstaender.bup` | BenchUp-Projekt mit beiden Rahmen, den acht Dominos, Maßen und Notizen; Build-Produkt aus dem Rezept (gzip) |
| `tools/build_model.py` | Rechnet die Geometrie aus den Kennzahlen und erzeugt `build.bup.jsonl` |
| `build.bup.jsonl` | Rezept, das das Projekt von Null aufbaut (ohne Dominos, die kommen aus dem Skript) |
| `tools/add_dominoes.py` | Trägt die acht Domino-Verbindungen in die Projektdatei ein, mehrfach ausführbar |
| `tools/set_display.py` | Setzt nach dem Neuaufbau Anzeige-Einheit (mm) und Flächendarstellung (Shaded) |
| `tools/set_finish.py` | Trägt nach dem Neuaufbau die Oberfläche ein: Schleifen 120/180/240 und 1× Holzöl |
| `tools/make_fussgehrung.py` | Zeichnet die isometrische Figur der Fußgehrung mit Sägeblattwinkel |
| `Makefile` | Baut Modell, Ansichten und PDF mit genauen Abhängigkeiten |
| `.github/workflows/assets.yml` | Baut auf GitHub alle Assets und hängt sie an ein Release |
| `docs/iso.png`, `docs/seite.png`, `docs/front.png` | Ansichten aus dem Modell |
| `docs/fussgehrung.png` | Isometrische Figur der Fußgehrung mit Sägeblattwinkel (in der Bauanleitung) |
| `docs/buche-textur.jpg` | Holzton-Vorlage, aus der die Farbe im Modell stammt |
| `docs/regalstollen-bauhaus.md` | Preis-, Gewichts- und Bestandsliste, Tabellen generiert |
| `docs/regalstollen-bauhaus.csv` | Dieselben Daten maschinenlesbar, eine Zeile je Variante |
| `docs/regalstollen-verfuegbarkeit.csv` | Bestand je Variante und Markt |
| `docs/beschlaege-bauhaus.md` | Die Beschläge der Kreuzung mit Produktlinks, Preisen und Bestand, generiert |
| `docs/beschlaege-bauhaus.csv` | Dieselben Daten maschinenlesbar, eine Zeile je Teil |
| `docs/beschlaege-verfuegbarkeit.csv` | Bestand der Beschläge je Markt |
| `docs/bauanleitung.pdf` | Bauanleitung für die Werkstatt, für A4 ausgedruckt |
| `docs/bauanleitung.typ` | Quelle der Anleitung, mit `typst compile docs/bauanleitung.typ` neu gebaut |
| `docs/kundenzeichnung.pdf` | Zeichnungen, Stückliste und Materialkosten für den Kunden |
| `docs/aufriss-1zu1.pdf` | 1:1-Aufriss der Seitenansicht als 16 A4-Kacheln mit Passmarken und 200-mm-Kontrollmaß |
| `docs/kundenzeichnung.typ` | Quelle des Kundendokuments |
| `docs/vorlagen/briefkopf.typ` | Gemeinsame Kopf-/Fußzeile und Seiteneinrichtung für die PDFs |
| `docs/rahmen-a.svg`, `docs/rahmen-b.svg` | bemaßte Rahmenzeichnungen 1:6, aus dem Modell erzeugt |
| `docs/kunden-daten.typ` | Stückliste, Beschläge, Kosten und Zeiten als Typst-Daten, erzeugt |
| `docs/etiketten.pdf` | Ein Etikett je Bauteil für den Thermoking, 57,86 × 64,21 mm |
| `docs/etiketten.typ` | Quelle der Etiketten; Seitengröße über `vorlagen/etikett.typ` |
| `docs/etiketten-legende.pdf` | Beispiel-Etikett 1:1 mit Legende und Outliner-Namen, für A4 |
| `docs/etiketten-legende.typ` | Quelle der Legende |
| `docs/etiketten-daten.typ` | Etikettendaten, erzeugt |
| `docs/vorlagen/etikett.typ` | gemeinsames Etikettenlayout für PDF und Legende |
| `tools/make_etiketten.py` | erzeugt die Etikettendaten aus Modell und Stückliste |
| `tools/make_kundenunterlagen.py` | erzeugt die beiden SVGs und `kunden-daten.typ` aus Modell und Preislisten |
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

Alles auf einmal baut das `Makefile`; es erzeugt nur, was sich geändert hat:

```sh
make            # .bup, die drei Ansichten, das PDF, die Kundenunterlagen, die Einkaufsliste und die Etiketten
make check      # check_model auf dem gebauten Modell
make kunden     # Rahmenzeichnungen, Stückliste und Materialkosten neu
make einkauf    # Einkaufsliste für den Baumarkt neu
make etiketten  # Werkstatt-Etiketten und die Legende bauen
make etiketten-drucken  # Etiketten ohne Skalierung an den Thermoking schicken
make dist       # alle fertigen Dateien in dist/ sammeln (der Anhang eines Releases)
make refresh    # Holz- und Beschlagslisten online neu holen
make clean      # erzeugte Dateien löschen (alles aus den Quellen neu baubar)
```

Von Grund auf neu bauen (entspricht `make`, überschreibt die Datei):

```sh
python3 tools/build_model.py > build.bup.jsonl
benchup new hackbrettstaender.bup --force --name "Hackbrettständer"
benchup call hackbrettstaender.bup --batch build.bup.jsonl --brief
python3 tools/add_dominoes.py hackbrettstaender.bup
python3 tools/set_display.py hackbrettstaender.bup
python3 tools/set_finish.py hackbrettstaender.bup
```

`tools/set_display.py` stellt nach dem Neuaufbau die Anzeige auf Millimeter und die Flächen auf Shaded; ohne den Schritt erschienen die eingefärbten Bretter als violette Platzhalter.

### Die `.bup` ist ein Build-Produkt

`hackbrettstaender.bup` entsteht vollständig aus `build.bup.jsonl` und den Skripten. `make` baut die Datei bei Bedarf neu und überschreibt sie dabei; alles, was nicht aus diesen Quellen stammt, geht verloren. Das betrifft den App-Zustand: BenchUp speichert die Datei als PNG-Container mit Vorschaubild, Projekt-ID, Viewports und Undo-Verlauf, das CLI schreibt eine reine gzip-Datei. Nach einem Neubau ist die `.bup` deshalb wieder gzip; ein in der App gespeicherter Thumbnail-Stand wird ersetzt. Quelle ist das Rezept, nicht die zuletzt gespeicherte App-Datei.

Die App ab Version 0.7.1 bemerkt eine geänderte Datei selbst und lädt sie neu; hat sie ungespeicherte Änderungen, fragt sie nach und man wählt „Reload from disk“.

### Assets bauen und veröffentlichen

`make dist` sammelt in `dist/`, was aus den Quellen fertig wird: das BenchUp-Projekt, die drei Ansichten, die Fußgehrung, die beiden Rahmenzeichnungen und die fünf PDFs. Dieselbe Sammlung baut `.github/workflows/assets.yml` bei jedem Push auf `main`, bei Pull Requests und von Hand über *Actions → Assets → Run workflow*; bei einem veröffentlichten Release hängt der Workflow sie an das Release.

Der Workflow räumt vorher mit `make clean` auf und lässt alles neu entstehen, damit jede Datei wirklich aus den Quellen kommt und nicht aus dem Repo. Mitgebracht werden muss, was der Läufer nicht hat: die BenchUp-CLI, festgelegt über `BENCHUP_REV` auf einen Commit aus `zerobuck3d/benchup` (die CLI liegt nicht auf crates.io), Typst in der Version aus `TYPST_VERSION`, Pillow und die Schriften IBM Plex – ohne die fallen PDFs und Fußgehrung auf Ersatzschriften zurück.

## Annahmen und offene Punkte

- Die Maße sind auf das konkrete Instrument ausgelegt (Rahmenbreiten 484/400, Auflagen 710/800, Abstand 320). Passt ein anderes Hackbrett nicht, die Konstanten in `tools/build_model.py` anpassen und neu bauen.
- Die Ecken sind als stumpfer Stoß mit Domino 6 × 40 mm modelliert. Weil das CLI die Verbindung noch nicht anbietet, trägt `tools/add_dominoes.py` sie ein; nach jedem Neubau aus dem Rezept muss das Skript laufen.
- Die vordere Auflage sitzt auf zwei Klötzen 40 × 40, die innen (hinten) an den Holmen unter der oberen Traverse leimen. Der obere Riegel bildet dabei eine 40 mm hohe Lippe vor dem Instrument; das Brett liegt auf den Klötzen dahinter auf.
- Die Kantenrundung ist **nicht** im Modell: Sobald eine Domino-Tasche im Brett sitzt, wertet BenchUp an diesem Brett keine Fräserprofile mehr aus und meldet es als nicht geschlossenen Körper. Das Modell zeigt die Bretter deshalb mit scharfen Kanten; R3 wird nach dem Verleimen in der Werkstatt gefräst und steht in der Anleitung. Wie die Abklebzonen liegen, zeigt `docs/kantenrundung.png`; die Rahmenzeichnungen markieren sie rot. An der Kreuzung und an den Stoßfugen bleibt es scharf.
- Bildtexturen kann BenchUp nicht auf Materialien legen; die Bretter tragen deshalb den aus der Textur entnommenen Farbton statt der Maserung.
- Die Fußgehrung ist im Modell nicht enthalten: Die Holme enden dort rechtwinklig, ihre Ecken reichen vorn etwa 15 mm, hinten etwa 7 mm unter die Bodenlinie. Auf der Werkbank werden die unteren Holmenden auf Gehrung angeschnitten (Sägeblatt vorn 24°, hinten 22°; rechnerisch 24,3°/21,8°), sodass eine etwa 40 × 20 mm große waagerechte Fläche aufliegt.
