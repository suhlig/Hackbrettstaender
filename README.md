# Hackbrettständer

Faltbarer X-Bock für ein Hackbrett, gebaut aus zwei geschlossenen Rechteckrahmen aus Buchen-Leimholz. Die Entscheidungen zu Material, Konstruktion, Werkzeugen, Kalkulation und Tool-Workarounds stehen in den [Entscheidungen](docs/entscheidungen/README.md).

![Isometrie](docs/iso.png)

## Maße

Herleitung und Kopplung der Maße: [Entscheidung 0003](docs/entscheidungen/0003-rahmenmasse-und-klappbarkeit.md), [Entscheidung 0004](docs/entscheidungen/0004-auflagen-neigung-und-gekoppelte-geometrie.md), [Entscheidung 0005](docs/entscheidungen/0005-saegeblattwinkel-und-fussgehrung.md).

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
| Standfläche | rund 320 mm tief (äußere Fußspannweite), vier Füße; Stellmaß-Tiefe 369 mm |
| Kanten | Nach dem Verleimen R3 gerundet; 60 mm um die Kreuzung und die Gehrungsflächen der Füße scharf (abkleben) |
| Öffnung begrenzen | Kette mit Haken, in Gliedern verstellbar |

## Holzton

Die Bretter sind im Modell im warmen Buchenton RGB 208/168/150 eingefärbt; die Texturvorlage liegt als `docs/buche-textur.jpg` im Repo. BenchUp kann keine Bildtexturen auf Materialien legen, deshalb steht der Farbton stellvertretend für die Maserung. Warum die Flächendarstellung auf **Shaded** stehen muss und wie `tools/set_display.py` das nach einem Neuaufbau setzt: [Entscheidung 0016](docs/entscheidungen/0016-holzton-als-farbflaeche.md).

## Zuschnitt

Fertigmaße, gemessen an der kurzen Seite der Gehrung; geschnitten wird mit geneigtem Sägeblatt direkt auf dieses Maß. Winkel, Gehrungszugabe und Überdeckung im Modell: [Entscheidung 0005](docs/entscheidungen/0005-saegeblattwinkel-und-fussgehrung.md) und [Entscheidung 0017](docs/entscheidungen/0017-modell-ueberdeckungen-als-workaround.md). Die Tabelle zeigt die Standardvariante (Variante 1); Aufteilung auf drei Stollen (rund 2 m Rest): [Entscheidung 0030](docs/entscheidungen/0030-zuschnitt-aus-drei-regalstollen.md).

Für den aktuellen Bau von zwei Ständern der Variante 2 werden beide Sätze gemeinsam zugeschnitten: 4 neue Regalstollen plus der rund 2 m lange Rest aus Variante 1 ergeben 12 m für 10,42 m Rohzuschnitt (20 Holzteile). Selbst mit 20 mm Putz je Stollen und 5 mm Sägekerbe je Schnitt bleiben rund 1,38 m Reserve. Aufteilung und Rechnung: [Entscheidung 0033](docs/entscheidungen/0033-zuschnitt-fuer-zwei-stander-variante-2.md).

| Teil | Länge | Stück |
|---|---|---|
| Rahmen A, Traverse oben | 400 mm | 1 |
| Rahmen A, Riegel unten (zwischen den Holmen) | 320 mm | 1 |
| Rahmen A, Holm links/rechts | 825 mm | 2 |
| Rahmen B, Traverse oben | 484 mm | 1 |
| Rahmen B, Riegel unten (zwischen den Holmen) | 404 mm | 1 |
| Rahmen B, Holm links/rechts | 783 mm | 2 |
| Klötze (aus demselben Stollen) | 40 × 40 mm | 2 |

## Beschläge

Die beiden Bolzen werden einmal über die Stoppmuttern eingestellt; beim Falten bleibt alles fest. Längen, Scheiben, Meterware und die geprüfte, aber verworfene Schlossschraube: [Entscheidung 0006](docs/entscheidungen/0006-kreuzung-mit-gewindestangen-und-stoppmuttern.md) und [Entscheidung 0007](docs/entscheidungen/0007-schlossschrauben-verworfen.md).

| Teil | Größe | Stück je Ständer |
|---|---|---|
| Gewindestange, auf 105 mm gekürzt | M8, verzinkt | 2 |
| Kunststoffscheibe in den 2-mm-Spalt | 17 × 8,4 mm | 2 |
| Unterlegscheibe außen | 25 × 8,4 mm | 4 |
| Stoppmutter | M8, DIN 985 | 4 |

## Dokumente und Werkstatt

- **`docs/bauanleitung.pdf`** (Quelle `docs/bauanleitung.typ`): Werkstattanleitung. Verbindungen, Oberfläche und Kantenrundung: [Entscheidung 0008](docs/entscheidungen/0008-rahmenecken-mit-domino.md), [Entscheidung 0009](docs/entscheidungen/0009-domino-verbindungen-per-nachbereitungsskript.md), [Entscheidung 0014](docs/entscheidungen/0014-oberflaeche-schleifen-und-oel.md), [Entscheidung 0015](docs/entscheidungen/0015-kantenrundung-nur-in-der-werkstatt.md).
- **`docs/kundenzeichnung.pdf`**: Seitenansicht und bemaßte Rahmen nach DIN 919-1 im Maßstab 1:5, Stückliste, Beschläge und Materialkosten; baut `make kunden`. Aufbau und Kalkulation: [Entscheidung 0021](docs/entscheidungen/0021-kundenunterlagen-aus-modellkennzahlen.md), [Entscheidung 0022](docs/entscheidungen/0022-kalkulation-rundung-und-zeitangaben.md), [Entscheidung 0029](docs/entscheidungen/0029-din-gerechte-zeichnungen.md).
- **`docs/aufriss-1zu1.pdf`**: Seitenansicht 1:1 als 16 A4-Kacheln; baut `make aufriss`. Details: [Entscheidung 0024](docs/entscheidungen/0024-aufriss-als-a4-kacheln.md).
- **`docs/einkaufsliste.pdf`**: Seite für den Marktbesuch; baut `make einkauf`. Details: [Entscheidung 0026](docs/entscheidungen/0026-baumarktdaten-und-einkaufsliste-generiert.md).
- **`docs/etiketten.pdf`**, **`docs/etiketten-legende.pdf`**: Werkstatt-Etiketten für den Thermoking und Legende; baut `make etiketten`, druckt `make etiketten-drucken`. Details: [Entscheidung 0023](docs/entscheidungen/0023-werkstatt-etiketten-fuer-thermoking.md).
- **PDF-Satz:** Typst, IBM Plex Sans/Mono und gemeinsame Vorlagen; Details: [Entscheidung 0025](docs/entscheidungen/0025-pdf-toolchain-typst-und-schriften.md).

Die BenchUp-App-Einstellungen für Materialkatalog, Preise und Leim sind Geräte-Einstellungen und nicht Teil des Builds; siehe [Entscheidung 0020](docs/entscheidungen/0020-benchup-app-einstellungen-nicht-im-build.md).

## Klappen

Rahmen A um die beiden Bolzen in die Öffnung von Rahmen B drehen. Es wird nichts gelöst; das Paket ist etwa 38 mm dick. Siehe [Entscheidung 0001](docs/entscheidungen/0001-faltbarer-x-bock-aus-zwei-rahmen.md) und [Entscheidung 0003](docs/entscheidungen/0003-rahmenmasse-und-klappbarkeit.md).

## Anpassen

Alle Maße rechnet `tools/build_model.py` aus den Konstanten oben im Skript und schreibt daraus das Rezept `build.bup.jsonl`, die angezeigten Zahlen in `docs/masse.typ` und die DIN-Zeichnungen `docs/rahmen-a.svg`, `docs/rahmen-b.svg` und `docs/seite.svg`; ändern und neu bauen. Welche Stellschrauben es gibt und wie sie sich koppeln, steht in [Entscheidung 0004](docs/entscheidungen/0004-auflagen-neigung-und-gekoppelte-geometrie.md); der parametrische Workflow in [Entscheidung 0018](docs/entscheidungen/0018-parametrisches-modell-und-rezept-als-quelle.md). Für ein anderes Instrument die Konstanten anpassen und neu bauen.

Der Briefkopf und das Logo kommen aus dem versionierten brand kit `github.com/suhlig/brand`; der Build holt den in `BRAND_VERSION` im `Makefile` gepinnten Tag `vX.Y.Z` nach `.cache/brand-<version>` und verlinkt ihn als `.cache/brand`. Für ein neues Release des brand kits dort die Version hochzählen und neu bauen; Details in [Entscheidung 0034](docs/entscheidungen/0034-briefkopf-aus-brand-kit.md).

## Varianten

Eine weitere Ausführung entsteht als Delta-Datei `varianten/<name>.toml`; sie nennt nur die abweichenden Kennzahlen aus `tools/build_model.py`, alles andere und alle gekoppelten Maße folgen daraus. Variante 1 steht als `varianten/1.toml`; ihre Kennzahlen entsprechen den Standardwerten. Variante 2 (`varianten/2.toml`) verwendet die Konstruktionsart `"rahmen"`: Rahmenbreiten und die Kettenmaße Fußmitte→Lochmitte→Oberkante sind vorgegeben; Winkel, Auflagenhöhen, Auflagenabstand und Zuschnitt werden daraus berechnet, der Öffnungswinkel bleibt variabel und wird über die Kette eingestellt. Format und Regeln: [Entscheidung 0031](docs/entscheidungen/0031-varianten-als-delta-dateien.md) und [Entscheidung 0032](docs/entscheidungen/0032-konstruktionsarten-auflagen-oder-rahmen.md).

```toml
# varianten/3.toml
AUFLAGE_VORN = 700.0
STAND_BREITE = 470.0
```

```sh
make VARIANTE=3              # oder: make variante NAME=3
make check VARIANTE=3
make clean VARIANTE=3
```

Die Variante landet vollständig unter `varianten/<name>/` (also etwa `varianten/1/` oder `varianten/2/`) mit `hackbrettstaender.bup`, Rezept und `docs/`; der Standard-Build mit `make` bleibt unverändert. Die Typst-Quellen und Vorlagen werden aus `docs/` in den Variantenordner kopiert und bleiben dieselbe Quelle. Unbekannte Kennzahlen, falsche Typen und nicht positive Werte brechen ab; `RAHMEN_VORN_BREITE` ist abgeleitet und folgt aus `STAND_BREITE`.

## Dateien

| Datei(en) | Inhalt |
|---|---|
| `hackbrettstaender.bup`, `build.bup.jsonl`, `tools/build_model.py` | BenchUp-Projekt (Build-Produkt), Rezept und Generator der Geometrie |
| `tools/add_dominoes.py`, `tools/set_display.py`, `tools/set_finish.py` | Nachbereitung nach dem Neuaufbau: Dominos, Anzeige, Oberfläche |
| `tools/variante.py`, `varianten/<name>.toml` | Variantenwahl, Delta-Dateien und Ausgabepfade |
| `Makefile`, `.github/workflows/assets.yml` | Build mit Abhängigkeiten (inkl. `BRAND_VERSION` für das brand kit); CI-Assets und Release-Anhang |
| `docs/iso.png`, `docs/seite.png`, `docs/front.png`, `docs/fussgehrung.png` | Ansichten und schematische Figuren |
| `docs/seite.svg` | Seitenansicht nach DIN 919-1 (Maßstab 1:5), Zeichnung HBS-03 der Bauanleitung |
| `docs/buche-textur.jpg` | Holzton-Vorlage |
| `docs/regalstollen-bauhaus.{md,csv}`, `docs/regalstollen-verfuegbarkeit.csv` | Holzpreise, Gewichte und Bestand (generiert) |
| `docs/beschlaege-bauhaus.{md,csv}`, `docs/beschlaege-verfuegbarkeit.csv` | Beschlagsdaten und Bestand (generiert) |
| `docs/bauanleitung.{pdf,typ}` | Bauanleitung und Typst-Quelle |
| `docs/masse.typ` | erzeugte Maßzahlen aus `tools/build_model.py` für die Typst-Dokumente |
| `docs/kundenzeichnung.{pdf,typ}`, `docs/kunden-daten.typ`, `docs/rahmen-a.svg`, `docs/rahmen-b.svg` | Kundendokument, Daten und Rahmenzeichnungen |
| `docs/aufriss-1zu1.{pdf,typ}`, `docs/aufriss-kacheln/` | 1:1-Aufriss als A4-Kacheln |
| `docs/einkaufsliste.{pdf,typ}` | Einkaufsliste für den Marktbesuch |
| `docs/etiketten.{pdf,typ}`, `docs/etiketten-legende.{pdf,typ}`, `docs/etiketten-daten.typ` | Etiketten, Legende und Daten |
| `docs/vorlagen/briefkopf.typ`, `docs/vorlagen/etikett.typ` | Weiterleitung auf den Briefkopf aus dem brand kit und Etikettenlayout |
| `tools/din_zeichnung.py`, `tools/make_seitenansicht.py`, `tools/make_masse.py` | DIN-Zeichnungsbausteine, Seitenansicht und Maßdaten aus `tools/build_model.py` |
| `tools/make_etiketten.py`, `tools/make_kundenunterlagen.py`, `tools/make_aufriss.py`, `tools/make_fussgehrung.py`, `tools/refresh_bauhaus.py` | Generatoren für Daten, Zeichnungen und Figuren |

## Befehle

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
make VARIANTE=1  # dasselbe für varianten/1.toml unter varianten/1/
make check      # check_model auf dem gebauten Modell
make kunden     # Rahmenzeichnungen, Stückliste und Materialkosten neu
make aufriss    # 1:1-Aufriss als A4-Kacheln neu
make einkauf    # Einkaufsliste für den Baumarkt neu
make etiketten  # Werkstatt-Etiketten und die Legende bauen
make etiketten-drucken  # Etiketten ohne Skalierung an den Thermoking schicken
make dist       # etiketten-legende.pdf und je Variante variante-<name>_* in dist/ sammeln
make refresh    # Holz- und Beschlagslisten online neu holen
make brand      # brand kit in der gepinnten Version nach .cache/ holen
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

## Build-Produkt und Veröffentlichung

`hackbrettstaender.bup` ist ein Build-Produkt aus `build.bup.jsonl` und den Skripten; `make` baut und überschreibt sie, App-Zustand geht dabei verloren. Details: [Entscheidung 0019](docs/entscheidungen/0019-bup-ist-build-produkt.md).

`make dist` sammelt die gemeinsame `etiketten-legende.pdf` und für jede Datei `varianten/*.toml` die fertigen Varianten-Assets als `variante-<name>_<datei>` in `dist/` (z. B. `variante-1_bauanleitung.pdf`); GitHub-Release-Assets erlauben keine Pfadtrenner in Dateinamen. `.github/workflows/assets.yml` baut dieselbe Sammlung, prüft alle Modelle und hängt sie an Releases. Details: [Entscheidung 0027](docs/entscheidungen/0027-reproduzierbare-assets-und-releases.md) und [Entscheidung 0032](docs/entscheidungen/0032-konstruktionsarten-auflagen-oder-rahmen.md).

## Annahmen und offene Punkte

Die bekannten Modellgrenzen und offenen Punkte stehen in den Entscheidungen: Instrumentenmaße ([Entscheidung 0003](docs/entscheidungen/0003-rahmenmasse-und-klappbarkeit.md), [Entscheidung 0018](docs/entscheidungen/0018-parametrisches-modell-und-rezept-als-quelle.md)), Domino-Nachbereitung ([Entscheidung 0009](docs/entscheidungen/0009-domino-verbindungen-per-nachbereitungsskript.md)), vordere Auflage ([Entscheidung 0012](docs/entscheidungen/0012-vordere-auflage-auf-zwei-kloetzen.md)), Kantenrundung ([Entscheidung 0015](docs/entscheidungen/0015-kantenrundung-nur-in-der-werkstatt.md)), Holzton ([Entscheidung 0016](docs/entscheidungen/0016-holzton-als-farbflaeche.md)) und Fußgehrung ([Entscheidung 0005](docs/entscheidungen/0005-saegeblattwinkel-und-fussgehrung.md)). Offene BenchUp-Feature-Requests: siehe [Entscheidung 0020](docs/entscheidungen/0020-benchup-app-einstellungen-nicht-im-build.md). Alle Entscheidungen im Überblick: [Entscheidungsindex](docs/entscheidungen/README.md).
