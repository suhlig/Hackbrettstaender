# Produkte des Hackbrettständers aus den Quellen erzeugen.
# Nur was sich geändert hat, wird neu gebaut; nichts hängt an einem Sammelziel.
#
#   make            alles: .bup, drei Ansichten, PDF, Kundenunterlagen, Einkaufsliste, Etiketten
#   make VARIANTE=<name>  dieselben Produkte für varianten/<name>.toml in varianten/<name>/
#   make variante NAME=<name>  dasselbe, als eigenes Ziel
#   make dist       Legende und Assets je Variante (variante-<name>_*) in dist/ sammeln
#   make check      Modell prüfen (check_model)
#   make kunden     Rahmenzeichnungen, Stückliste und Materialkosten neu bauen
#   make aufriss    1:1-Aufriss für die Werkstatt als A4-Kacheln (PDF) neu bauen
#   make einkauf    Einkaufsliste für den Baumarkt neu bauen
#   make etiketten  Werkstatt-Etiketten für die 58-mm-Rolle bauen
#   make refresh    Holz- und Beschlagslisten online neu holen
#   make brand      brand kit in der gepinnten Version nach .cache/ holen
#   make clean      erzeugte Dateien löschen (mit VARIANTE= nur diese Variante)

.DEFAULT_GOAL := all

VARIANTE := $(strip $(VARIANTE))
VARIANTEN := $(sort $(basename $(notdir $(wildcard varianten/*.toml))))
VDIR    := varianten/$(VARIANTE)
BUP     := hackbrettstaender.bup
RECIPE  := build.bup.jsonl
DOCS    := docs
VARIANTE_DATEI :=
KUNDEN_STAMP := .cache/kundenunterlagen.stamp
DIST    := dist

# Briefkopf und Logo kommen aus dem versionierten brand kit. Für ein neues
# Release des brand kits hier die Version hochzählen; der Build holt den Tag
# v$(BRAND_VERSION) aus BRAND_REPO nach .cache/brand-$(BRAND_VERSION) und
# legt .cache/brand darauf um. BRAND_REPO lässt sich für lokale Tests auf einen
# Pfad oder eine andere URL setzen.
BRAND_VERSION ?= 1.2.0
BRAND_REPO    ?= https://github.com/suhlig/brand.git
BRAND_TAG     := v$(BRAND_VERSION)
BRAND_CACHE   := .cache/brand-$(BRAND_VERSION)
BRAND_TEMPLATE := $(BRAND_CACHE)/templates/briefkopf.typ
BRAND_ICON    := $(BRAND_CACHE)/assets/logo/01-plex-stack-icon.svg
BRAND_LINK    := .cache/brand

ifneq ($(VARIANTE),)
    DOCS    := $(VDIR)/docs
    BUP     := $(VDIR)/hackbrettstaender.bup
    RECIPE  := $(VDIR)/build.bup.jsonl
    VARIANTE_DATEI := varianten/$(VARIANTE).toml
    KUNDEN_STAMP := $(VDIR)/.cache/kundenunterlagen.stamp
    DIST    := $(VDIR)/dist
    export HBS_VARIANTE := $(VARIANTE)
endif

ISO     := $(DOCS)/iso.png
FRONT   := $(DOCS)/front.png
SEITE   := $(DOCS)/seite.png
SEITE_SVG := $(DOCS)/seite.svg
VIEWS   := $(ISO) $(FRONT) $(SEITE)
FIG     := $(DOCS)/fussgehrung.png
PDF     := $(DOCS)/bauanleitung.pdf
KUNDENDATEN := $(DOCS)/kunden-daten.typ
MASSE   := $(DOCS)/masse.typ
RAHMEN_A := $(DOCS)/rahmen-a.svg
RAHMEN_B := $(DOCS)/rahmen-b.svg
KUNDE   := $(DOCS)/kundenzeichnung.pdf
AUFRISS := $(DOCS)/aufriss-1zu1.pdf
AUFRISS_TYP := $(DOCS)/aufriss-1zu1.typ
EINKAUF := $(DOCS)/einkaufsliste.pdf
ETIKETTEN := $(DOCS)/etiketten.pdf
ETIKETTEN_DATEN := $(DOCS)/etiketten-daten.typ
LEGENDE := $(DOCS)/etiketten-legende.pdf
# Was ein Release je Variante bekommt: fertige Dokumente, Bilder und das Projekt
DOC_ASSET_NAMES := iso.png front.png seite.png fussgehrung.png aufriss-1zu1.pdf bauanleitung.pdf rahmen-a.svg rahmen-b.svg seite.svg kundenzeichnung.pdf einkaufsliste.pdf etiketten.pdf
ASSETS  := $(BUP) $(addprefix $(DOCS)/,$(DOC_ASSET_NAMES))
# Muss zu den Maßen oben in docs/vorlagen/etikett.typ passen
ETIKETT_SEITE := 57.86x64.21mm

# Die Typst-Quellen bleiben für alle Varianten dieselben; in den
# Varianten-Ausgabeordner werden sie beim Bauen kopiert (Build-Kopie, keine
# zweite Quelle). Die Daten (masse.typ usw.) erzeugt der jeweilige Lauf.
TYPST_QUELLEN := docs/bauanleitung.typ docs/kundenzeichnung.typ docs/einkaufsliste.typ docs/etiketten.typ docs/etiketten-legende.typ
TYPST_VORLAGEN := $(wildcard docs/vorlagen/*.typ)
ifneq ($(VARIANTE),)
$(patsubst docs/%,$(DOCS)/%,$(TYPST_QUELLEN)): $(DOCS)/%: docs/%
	@mkdir -p $(dir $@)
	cp $< $@
$(patsubst docs/%,$(DOCS)/%,$(TYPST_VORLAGEN)): $(DOCS)/%: docs/%
	@mkdir -p $(dir $@)
	cp $< $@
endif

.PHONY: all assets check kunden aufriss einkauf etiketten etiketten-drucken refresh clean dist dist-varianten variante brand

all: $(ASSETS) $(LEGENDE)

assets: $(ASSETS)

variante:
	@test -n "$(NAME)" || { echo "Aufruf: make variante NAME=<name>  (erwartet varianten/<name>.toml)"; exit 1; }
	@$(MAKE) --no-print-directory VARIANTE=$(NAME)

# brand kit: den gepinnten Tag einmal klonen; .cache/brand zeigt auf die
# aktive Version, damit die Typst-Quellen ohne Versionsnummer importieren.
$(BRAND_TEMPLATE):
	@mkdir -p $(dir $(BRAND_CACHE))
	@rm -rf $(BRAND_CACHE).tmp
	git -c advice.detachedHead=false clone --quiet --depth 1 --branch $(BRAND_TAG) $(BRAND_REPO) $(BRAND_CACHE).tmp
	@test -f $(BRAND_CACHE).tmp/templates/briefkopf.typ || { echo "brand kit $(BRAND_TAG): templates/briefkopf.typ fehlt"; rm -rf $(BRAND_CACHE).tmp; exit 1; }
	@rm -rf $(BRAND_CACHE)
	@mv $(BRAND_CACHE).tmp $(BRAND_CACHE)

$(BRAND_ICON): $(BRAND_TEMPLATE)
	@test -f $@ || { echo "brand kit $(BRAND_TAG): assets/logo/01-plex-stack-icon.svg fehlt"; exit 1; }

brand: | $(BRAND_TEMPLATE)
	@mkdir -p $(dir $(BRAND_LINK))
	@ln -sfn brand-$(BRAND_VERSION) $(BRAND_LINK)

# Rezept aus dem Generator (Kennzahlen stehen in tools/build_model.py)
$(RECIPE): tools/build_model.py tools/variante.py $(VARIANTE_DATEI)
	@mkdir -p $(dir $@)
	python3 tools/build_model.py > $@

# BenchUp-Projekt aus Rezept, Dominos, Anzeige und Oberfläche.
# Achtung: ersetzt die .bup vollständig; App-Zustand (Thumbnail, Projekt-ID,
# Viewports, Undo) geht verloren. Quelle ist das Rezept, nicht die App-Datei.
$(BUP): $(RECIPE) tools/add_dominoes.py tools/set_display.py tools/set_finish.py tools/variante.py
	@mkdir -p $(dir $@)
	    benchup new $@ --force --name "Hackbrettständer"
	benchup call $@ --batch $(RECIPE) --brief
	python3 tools/add_dominoes.py $@
	python3 tools/set_display.py $@
	python3 tools/set_finish.py $@

# Ansichten: je Datei ein eigener Lauf, damit nur die veraltete neu gerendert wird
$(ISO): $(BUP)
	@mkdir -p $(dir $@)
	benchup render $(BUP) -o $@ --view iso --size 1600x1200

$(FRONT): $(BUP)
	@mkdir -p $(dir $@)
	benchup render $(BUP) -o $@ --view front --size 1600x1200

$(SEITE): $(BUP)
	@mkdir -p $(dir $@)
	benchup render $(BUP) -o $@ --view left --size 1600x1200

# bemaßte Fußgehrung (schematische Schnittfigur)
$(FIG): tools/make_fussgehrung.py tools/build_model.py tools/variante.py $(VARIANTE_DATEI)
	@mkdir -p $(dir $@)
	python3 tools/make_fussgehrung.py $@

# DIN-gerechte Seitenansicht (HBS-03) aus den Modellkennzahlen
$(SEITE_SVG): tools/make_seitenansicht.py tools/din_zeichnung.py tools/build_model.py tools/variante.py $(VARIANTE_DATEI)
	@mkdir -p $(dir $@)
	python3 tools/make_seitenansicht.py

# Angezeigte Maße für die Typst-Dokumente aus derselben Quelle
$(MASSE): tools/make_masse.py tools/build_model.py tools/variante.py $(VARIANTE_DATEI)
	@mkdir -p $(dir $@)
	python3 tools/make_masse.py

# PDF aus der Typst-Quelle und genau den Bildern, die sie einbindet
$(PDF): $(DOCS)/bauanleitung.typ $(DOCS)/vorlagen/briefkopf.typ $(BRAND_TEMPLATE) $(BRAND_ICON) $(ISO) $(FIG) $(RAHMEN_A) $(RAHMEN_B) $(SEITE_SVG) $(MASSE) | brand
	@mkdir -p $(dir $@)
	typst compile --root . $(DOCS)/bauanleitung.typ $@

# Kundenunterlagen: zwei bemaßte Rahmenzeichnungen und die Zahlendaten für Typst.
# Der Stamp verhindert, dass der Generator für jede der drei Dateien neu läuft.
$(KUNDEN_STAMP): $(BUP) tools/make_kundenunterlagen.py tools/din_zeichnung.py tools/build_model.py tools/variante.py $(VARIANTE_DATEI) docs/regalstollen-bauhaus.csv docs/beschlaege-bauhaus.csv docs/regalstollen-bauhaus.md docs/beschlaege-bauhaus.md docs/zeiterfassung.csv
	@mkdir -p $(dir $@)
	python3 tools/make_kundenunterlagen.py
	@touch $@

$(KUNDENDATEN) $(RAHMEN_A) $(RAHMEN_B): $(KUNDEN_STAMP)
	@test -f $@ || python3 tools/make_kundenunterlagen.py
	@touch $@

$(KUNDE): $(DOCS)/kundenzeichnung.typ $(DOCS)/vorlagen/briefkopf.typ $(BRAND_TEMPLATE) $(BRAND_ICON) $(KUNDENDATEN) $(RAHMEN_A) $(RAHMEN_B) $(ISO) $(SEITE_SVG) $(MASSE) | brand
	@mkdir -p $(dir $@)
	typst compile --root . $(DOCS)/kundenzeichnung.typ $@

kunden: $(ISO) $(SEITE_SVG) $(MASSE) $(DOCS)/kundenzeichnung.typ $(DOCS)/vorlagen/briefkopf.typ $(BRAND_TEMPLATE) $(BRAND_ICON) | brand
	python3 tools/make_kundenunterlagen.py
	@mkdir -p $(dir $(KUNDE))
	typst compile --root . $(DOCS)/kundenzeichnung.typ $(KUNDE)

# 1:1-Aufriss (Seitenansicht X-Bock): 16 A4-Kacheln plus Übersichtsblatt.
aufriss: $(AUFRISS)

$(AUFRISS): tools/make_aufriss.py tools/build_model.py tools/variante.py $(VARIANTE_DATEI)
	python3 tools/make_aufriss.py
	@mkdir -p $(dir $@)
	typst compile --root . $(DOCS)/aufriss-1zu1.typ $@

# Einkaufsliste: eine Seite, Mengen und Artikelnummern aus dem Projekt
einkauf: $(EINKAUF)

$(EINKAUF): $(DOCS)/einkaufsliste.typ $(DOCS)/vorlagen/briefkopf.typ $(BRAND_TEMPLATE) $(BRAND_ICON) $(MASSE) | brand
	@mkdir -p $(dir $@)
	typst compile --root . $(DOCS)/einkaufsliste.typ $@

check: $(BUP)
	benchup call $(BUP) check_model '{}'

# Etiketten: eine Seite je Bauteil, in der Papiergröße des Thermoking
$(ETIKETTEN_DATEN): tools/make_etiketten.py tools/make_kundenunterlagen.py tools/build_model.py tools/variante.py $(VARIANTE_DATEI)
	python3 tools/make_etiketten.py

$(ETIKETTEN): $(DOCS)/etiketten.typ $(DOCS)/vorlagen/etikett.typ $(ETIKETTEN_DATEN)
	@mkdir -p $(dir $@)
	typst compile --root . $(DOCS)/etiketten.typ $@

$(LEGENDE): $(DOCS)/etiketten-legende.typ $(DOCS)/vorlagen/etikett.typ $(DOCS)/vorlagen/briefkopf.typ $(BRAND_TEMPLATE) $(BRAND_ICON) $(ETIKETTEN_DATEN) $(MASSE) | brand
	@mkdir -p $(dir $@)
	typst compile --root . $(DOCS)/etiketten-legende.typ $@

etiketten: $(ETIKETTEN) $(LEGENDE)

# Direkt auf die Rolle, ohne Skalierung (der Treiber kennt nur 57,86 mm Breite)
etiketten-drucken: $(ETIKETTEN)
	lp -d Thermoking -o PageSize=$(ETIKETT_SEITE) -o print-scaling=none $<

refresh:
	python3 tools/refresh_bauhaus.py --refresh

# Alles Fertige an einem Ort, flach und ohne Zwischendateien (Typst-Daten,
# Rezept). Ohne VARIANTE entsteht die gemeinsame Etiketten-Legende und für
# jede varianten/*.toml die Varianten-Assets als variante-<name>_<datei> in
# dist/. Das ist der Anhang eines Releases; GitHub-Release-Assets erlauben
# keine Pfadtrenner in Dateinamen.
ifeq ($(VARIANTE),)
dist: $(ASSETS) $(LEGENDE)
	rm -rf $(DIST)
	mkdir -p $(DIST)
	cp $(LEGENDE) $(DIST)/etiketten-legende.pdf
	@$(MAKE) --no-print-directory dist-varianten
else
dist: $(ASSETS)
	rm -rf $(DIST)
	mkdir -p $(DIST)
	cp $(ASSETS) $(DIST)/
endif

dist-varianten:
	@mkdir -p $(DIST)
	@for v in $(VARIANTEN); do \
		echo "Variante $$v: Assets bauen"; \
		$(MAKE) --no-print-directory VARIANTE=$$v assets || exit 1; \
		cp "varianten/$$v/hackbrettstaender.bup" "$(DIST)/variante-$${v}_hackbrettstaender.bup" || exit 1; \
		for f in $(DOC_ASSET_NAMES); do \
			cp "varianten/$$v/docs/$$f" "$(DIST)/variante-$${v}_$${f}" || exit 1; \
		done; \
	done

ifeq ($(VARIANTE),)
clean:
	rm -f $(RECIPE) $(BUP) $(VIEWS) $(FIG) $(PDF) $(KUNDENDATEN) $(MASSE) $(RAHMEN_A) $(RAHMEN_B) $(SEITE_SVG) $(KUNDE) $(AUFRISS) $(AUFRISS_TYP) $(EINKAUF) $(ETIKETTEN) $(ETIKETTEN_DATEN) $(LEGENDE) $(KUNDEN_STAMP)
	rm -rf $(DOCS)/aufriss-kacheln
	rm -rf $(DIST)
	rm -rf varianten/*/
else
clean:
	rm -rf $(VDIR)
endif
