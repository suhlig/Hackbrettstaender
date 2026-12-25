# Entscheidung 0025: PDF-Toolchain: Typst, IBM Plex und gemeinsame Vorlagen

- **Status:** Angenommen

## Kontext

Bauanleitung, Kundenzeichnung, Einkaufsliste, Aufriss und Etiketten sollen als druckbare PDFs mit einheitlichem Erscheinungsbild entstehen. Einige davon werden aus Generatordaten gespeist.

## Entscheidung

Die PDFs werden mit Typst aus `.typ`-Quellen gebaut. Die Quellen liegen neben den erzeugten Dokumenten in `docs/`; erzeugte PDFs sind nicht im Repository, sondern werden mit `make` neu gebaut.

Die PDFs setzen **IBM Plex Sans** (Text und Zeichnungen) und **IBM Plex Mono** (Fußzeile) voraus. Beide müssen installiert sein; sonst fällt Typst auf Ersatzschriften zurück. Kopf- und Fußzeile stehen in `docs/vorlagen/briefkopf.typ`; mehrere PDFs importieren sie. Der Briefkopf selbst kommt seit [Entscheidung 0034](0034-briefkopf-aus-brand-kit.md) aus dem versionierten brand kit. Das Etikettenlayout teilen sich Etiketten und Legende über `docs/vorlagen/etikett.typ`.

Implizit ist entschieden, Typst als Satzwerkzeug zu verwenden, Schriften nicht einzubetten, sondern auf die Installation der IBM-Plex-Familien auf dem Buildsystem zu setzen, und gemeinsame Layoutteile in Vorlagen auszulagern statt in jedem Dokument zu duplizieren.

## Konsequenzen

Ohne IBM Plex weichen die PDFs auf Ersatzschriften aus; der CI-Workflow installiert die Schriften deshalb mit (Entscheidung 0027). Änderungen an Kopf- und Fußzeile wirken über die gemeinsame Vorlage auf mehrere PDFs. Die Typst-Quellen und die Python-Generatoren sind Teil des Repositorys, die PDFs selbst nur Build-Produkte.

## Quelle

`README.md`: „Zeichnung und Kalkulation für den Kunden“ (Absatz zu IBM Plex), „Dateien“, `Makefile`.
