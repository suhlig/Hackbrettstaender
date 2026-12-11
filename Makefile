# Produkte des Hackbrettständers aus den Quellen erzeugen.
# Nur was sich geändert hat, wird neu gebaut; nichts hängt an einem Sammelziel.
#
#   make            alles: .bup, drei Ansichten, PDF, Kundenunterlagen, Einkaufsliste
#   make check      Modell prüfen (check_model)
#   make kunden     Rahmenzeichnungen, Stückliste und Materialkosten neu bauen
#   make einkauf    Einkaufsliste für den Baumarkt neu bauen
#   make refresh    Holz- und Beschlagslisten online neu holen
#   make clean      erzeugte Dateien löschen (alles aus den Quellen neu baubar)

BUP     := hackbrettstaender.bup
RECIPE  := build.bup.jsonl
ISO     := docs/iso.png
FRONT   := docs/front.png
SEITE   := docs/seite.png
VIEWS   := $(ISO) $(FRONT) $(SEITE)
FIG     := docs/fussgehrung.png
PDF     := docs/bauanleitung.pdf
KUNDENDATEN := docs/kunden-daten.typ
RAHMEN_A := docs/rahmen-a.svg
RAHMEN_B := docs/rahmen-b.svg
KUNDE   := docs/kundenzeichnung.pdf
KUNDEN_STAMP := .cache/kundenunterlagen.stamp
EINKAUF := docs/einkaufsliste.pdf

.PHONY: all check kunden einkauf refresh clean

all: $(BUP) $(VIEWS) $(FIG) $(PDF) $(KUNDE) $(EINKAUF)

# Rezept aus dem Generator (Kennzahlen stehen in tools/build_model.py)
$(RECIPE): tools/build_model.py
	python3 tools/build_model.py > $@

# BenchUp-Projekt aus Rezept, Dominos, Anzeige und Oberfläche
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
$(FIG): tools/make_fussgehrung.py
	python3 tools/make_fussgehrung.py $@

# PDF aus der Typst-Quelle und genau den Bildern, die sie einbindet
$(PDF): docs/bauanleitung.typ $(ISO) $(SEITE) $(FIG)
	typst compile docs/bauanleitung.typ $@

# Kundenunterlagen: zwei bemaßte Rahmenzeichnungen und die Zahlendaten für Typst.
# Der Stamp verhindert, dass der Generator für jede der drei Dateien neu läuft.
$(KUNDEN_STAMP): $(BUP) tools/make_kundenunterlagen.py tools/build_model.py docs/regalstollen-bauhaus.csv docs/beschlaege-bauhaus.csv docs/regalstollen-bauhaus.md docs/beschlaege-bauhaus.md docs/zeiterfassung.csv
	@mkdir -p $(dir $@)
	python3 tools/make_kundenunterlagen.py
	@touch $@

$(KUNDENDATEN) $(RAHMEN_A) $(RAHMEN_B): $(KUNDEN_STAMP)
	@test -f $@ || python3 tools/make_kundenunterlagen.py
	@touch $@

$(KUNDE): docs/kundenzeichnung.typ $(KUNDENDATEN) $(RAHMEN_A) $(RAHMEN_B) $(ISO) $(SEITE)
	typst compile docs/kundenzeichnung.typ $@

kunden: $(ISO) $(SEITE)
	python3 tools/make_kundenunterlagen.py
	typst compile docs/kundenzeichnung.typ docs/kundenzeichnung.pdf

# Einkaufsliste: eine Seite, Mengen und Artikelnummern aus dem Projekt
einkauf: $(EINKAUF)

$(EINKAUF): docs/einkaufsliste.typ docs/vorlagen/briefkopf.typ
	typst compile docs/einkaufsliste.typ $@

check: $(BUP)
	benchup call $(BUP) check_model '{}'

refresh:
	python3 tools/refresh_bauhaus.py --refresh

clean:
	rm -f $(RECIPE) $(BUP) $(VIEWS) $(FIG) $(PDF) $(KUNDENDATEN) $(RAHMEN_A) $(RAHMEN_B) $(KUNDE) $(EINKAUF) $(KUNDEN_STAMP)
