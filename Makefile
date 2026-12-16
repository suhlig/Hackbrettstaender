# Produkte des Hackbrettständers aus den Quellen erzeugen.
# Nur was sich geändert hat, wird neu gebaut; nichts hängt an einem Sammelziel.
#
#   make            alles: .bup, drei Ansichten, PDF, Kundenunterlagen, Einkaufsliste, Etiketten
#   make dist       dieselben Dateien gesammelt in dist/ (das hängt der Release an)
#   make check      Modell prüfen (check_model)
#   make kunden     Rahmenzeichnungen, Stückliste und Materialkosten neu bauen
#   make aufriss    1:1-Aufriss für die Werkstatt als A4-Kacheln (PDF) neu bauen
#   make einkauf    Einkaufsliste für den Baumarkt neu bauen
#   make etiketten  Werkstatt-Etiketten für die 58-mm-Rolle bauen
#   make refresh    Holz- und Beschlagslisten online neu holen
#   make clean      erzeugte Dateien löschen (alles aus den Quellen neu baubar)

BUP     := hackbrettstaender.bup
RECIPE  := build.bup.jsonl
ISO     := docs/iso.png
FRONT   := docs/front.png
SEITE   := docs/seite.png
SEITE_SVG := docs/seite.svg
VIEWS   := $(ISO) $(FRONT) $(SEITE)
FIG     := docs/fussgehrung.png
KANTEN  := docs/kantenrundung.png
PDF     := docs/bauanleitung.pdf
KUNDENDATEN := docs/kunden-daten.typ
MASSE   := docs/masse.typ
RAHMEN_A := docs/rahmen-a.svg
RAHMEN_B := docs/rahmen-b.svg
KUNDE   := docs/kundenzeichnung.pdf
AUFRISS := docs/aufriss-1zu1.pdf
AUFRISS_TYP := docs/aufriss-1zu1.typ
KUNDEN_STAMP := .cache/kundenunterlagen.stamp
EINKAUF := docs/einkaufsliste.pdf
ETIKETTEN := docs/etiketten.pdf
ETIKETTEN_DATEN := docs/etiketten-daten.typ
LEGENDE := docs/etiketten-legende.pdf
DIST    := dist
# Was ein Release als Anhang bekommt: fertige Dokumente, Bilder und das Projekt
ASSETS  := $(BUP) $(VIEWS) $(FIG) $(KANTEN) $(PDF) $(RAHMEN_A) $(RAHMEN_B) $(SEITE_SVG) $(KUNDE) $(AUFRISS) $(EINKAUF) $(ETIKETTEN) $(LEGENDE)
# Muss zu den Maßen oben in docs/vorlagen/etikett.typ passen
ETIKETT_SEITE := 57.86x64.21mm

.PHONY: all check kunden aufriss einkauf etiketten etiketten-drucken refresh clean dist

all: $(BUP) $(VIEWS) $(FIG) $(KANTEN) $(PDF) $(KUNDE) $(AUFRISS) $(EINKAUF) $(ETIKETTEN) $(LEGENDE)

# Rezept aus dem Generator (Kennzahlen stehen in tools/build_model.py)
$(RECIPE): tools/build_model.py
	python3 tools/build_model.py > $@

# BenchUp-Projekt aus Rezept, Dominos, Anzeige und Oberfläche.
# Achtung: ersetzt die .bup vollständig; App-Zustand (Thumbnail, Projekt-ID,
# Viewports, Undo) geht verloren. Quelle ist das Rezept, nicht die App-Datei.
$(BUP): $(RECIPE) tools/add_dominoes.py tools/set_display.py tools/set_finish.py
	benchup new $@ --force --name "Hackbrettständer"
	benchup call $@ --batch $(RECIPE) --brief
	python3 tools/add_dominoes.py $@
	python3 tools/set_display.py $@
	python3 tools/set_finish.py $@

# Ansichten: je Datei ein eigener Lauf, damit nur die veraltete neu gerendert wird
$(ISO): $(BUP)
	benchup render $(BUP) -o $@ --view iso --size 1600x1200

$(FRONT): $(BUP)
	benchup render $(BUP) -o $@ --view front --size 1600x1200

$(SEITE): $(BUP)
	benchup render $(BUP) -o $@ --view left --size 1600x1200

# bemaßte Fußgehrung (schematische Schnittfigur)
$(FIG): tools/make_fussgehrung.py tools/build_model.py
	python3 tools/make_fussgehrung.py $@

# Kantenrundung R3 und Eckennacharbeit
$(KANTEN): tools/make_kantenrundung.py tools/build_model.py
	python3 tools/make_kantenrundung.py $@

# DIN-gerechte Seitenansicht (Abbildung 6) aus den Modellkennzahlen
$(SEITE_SVG): tools/make_seitenansicht.py tools/din_zeichnung.py tools/build_model.py
	python3 tools/make_seitenansicht.py

# Angezeigte Maße für die Typst-Dokumente aus derselben Quelle
$(MASSE): tools/make_masse.py tools/build_model.py
	python3 tools/make_masse.py

# PDF aus der Typst-Quelle und genau den Bildern, die sie einbindet
$(PDF): docs/bauanleitung.typ $(ISO) $(FIG) $(KANTEN) $(RAHMEN_A) $(RAHMEN_B) $(SEITE_SVG) $(MASSE)
	typst compile docs/bauanleitung.typ $@

# Kundenunterlagen: zwei bemaßte Rahmenzeichnungen und die Zahlendaten für Typst.
# Der Stamp verhindert, dass der Generator für jede der drei Dateien neu läuft.
$(KUNDEN_STAMP): $(BUP) tools/make_kundenunterlagen.py tools/din_zeichnung.py tools/build_model.py docs/regalstollen-bauhaus.csv docs/beschlaege-bauhaus.csv docs/regalstollen-bauhaus.md docs/beschlaege-bauhaus.md docs/zeiterfassung.csv
	@mkdir -p $(dir $@)
	python3 tools/make_kundenunterlagen.py
	@touch $@

$(KUNDENDATEN) $(RAHMEN_A) $(RAHMEN_B): $(KUNDEN_STAMP)
	@test -f $@ || python3 tools/make_kundenunterlagen.py
	@touch $@

$(KUNDE): docs/kundenzeichnung.typ $(KUNDENDATEN) $(RAHMEN_A) $(RAHMEN_B) $(ISO) $(SEITE_SVG) $(MASSE)
	typst compile docs/kundenzeichnung.typ $@

kunden: $(ISO) $(SEITE_SVG) $(MASSE)
	python3 tools/make_kundenunterlagen.py
	typst compile docs/kundenzeichnung.typ docs/kundenzeichnung.pdf

# 1:1-Aufriss (Seitenansicht X-Bock): 16 A4-Kacheln plus Übersichtsblatt.
aufriss: $(AUFRISS)

$(AUFRISS): tools/make_aufriss.py tools/build_model.py
	python3 tools/make_aufriss.py
	typst compile docs/aufriss-1zu1.typ $@

# Einkaufsliste: eine Seite, Mengen und Artikelnummern aus dem Projekt
einkauf: $(EINKAUF)

$(EINKAUF): docs/einkaufsliste.typ docs/vorlagen/briefkopf.typ $(MASSE)
	typst compile docs/einkaufsliste.typ $@

check: $(BUP)
	benchup call $(BUP) check_model '{}'

# Etiketten: eine Seite je Bauteil, in der Papiergröße des Thermoking
$(ETIKETTEN_DATEN): tools/make_etiketten.py tools/make_kundenunterlagen.py tools/build_model.py
	python3 tools/make_etiketten.py

$(ETIKETTEN): docs/etiketten.typ $(ETIKETTEN_DATEN) docs/vorlagen/etikett.typ
	typst compile docs/etiketten.typ $@

$(LEGENDE): docs/etiketten-legende.typ $(ETIKETTEN_DATEN) $(MASSE) docs/vorlagen/etikett.typ docs/vorlagen/briefkopf.typ
	typst compile docs/etiketten-legende.typ $@

etiketten: $(ETIKETTEN) $(LEGENDE)

# Direkt auf die Rolle, ohne Skalierung (der Treiber kennt nur 57,86 mm Breite)
etiketten-drucken: $(ETIKETTEN)
	lp -d Thermoking -o PageSize=$(ETIKETT_SEITE) -o print-scaling=none $<

refresh:
	python3 tools/refresh_bauhaus.py --refresh

# Alles Fertige an einem Ort, flach und ohne Zwischendateien
# (Typst-Daten, Rezept). Das ist der Anhang eines Releases.
dist: $(ASSETS)
	rm -rf $(DIST)
	mkdir -p $(DIST)
	cp $(ASSETS) $(DIST)/

clean:
	rm -f $(RECIPE) $(BUP) $(VIEWS) $(FIG) $(KANTEN) $(PDF) $(KUNDENDATEN) $(MASSE) $(RAHMEN_A) $(RAHMEN_B) $(SEITE_SVG) $(KUNDE) $(AUFRISS) $(AUFRISS_TYP) $(EINKAUF) $(ETIKETTEN) $(ETIKETTEN_DATEN) $(LEGENDE) $(KUNDEN_STAMP)
	rm -rf docs/aufriss-kacheln
	rm -rf $(DIST)
