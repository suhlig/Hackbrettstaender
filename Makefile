# Produkte des Hackbrettständers aus den Quellen erzeugen.
# Nur was sich geändert hat, wird neu gebaut; nichts hängt an einem Sammelziel.
#
#   make            alles: .bup, drei Ansichten, PDF
#   make check      Modell prüfen (check_model)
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

.PHONY: all check refresh clean

all: $(BUP) $(VIEWS) $(FIG) $(PDF)

# Rezept aus dem Generator (Kennzahlen stehen in tools/build_model.py)
$(RECIPE): tools/build_model.py
	python3 tools/build_model.py > $@

# BenchUp-Projekt aus Rezept, Dominos und Anzeige-Einstellungen
$(BUP): $(RECIPE) tools/add_dominoes.py tools/set_display.py
	benchup new $@ --force --name "Hackbrettständer"
	benchup call $@ --batch $(RECIPE) --brief
	python3 tools/add_dominoes.py $@
	python3 tools/set_display.py $@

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

check: $(BUP)
	benchup call $(BUP) check_model '{}'

refresh:
	python3 tools/refresh_bauhaus.py --refresh

clean:
	rm -f $(RECIPE) $(BUP) $(VIEWS) $(FIG) $(PDF)
