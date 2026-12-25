# Entscheidung 0034: Briefkopf aus dem versionierten brand kit

- **Status:** Angenommen

## Kontext

Der neue Briefkopf liegt im Repository `github.com/suhlig/brand` unter `templates/briefkopf.typ` und soll in den Hackbrettständer-Dokumenten verwendet werden, ohne ihn als Kopie im Hackbrettständer-Repository zu pflegen. Änderungen am Briefkopf oder am Logo sollen über ein Release des brand kits ankommen und dort versioniert sein.

## Entscheidung

Das brand kit ist eine versionierte Build-Abhängigkeit. Im `Makefile` pinnt `BRAND_VERSION` den Git-Tag `v$(BRAND_VERSION)` aus `BRAND_REPO`; der Build klont diesen Tag nach `.cache/brand-$(BRAND_VERSION)` und legt den Symlink `.cache/brand` auf die aktive Version. `docs/vorlagen/briefkopf.typ` ist nur noch eine Weiterleitung auf `/.cache/brand/templates/briefkopf.typ`; die Typst-Aufrufe laufen mit `--root .`, damit der Import relativ zur Projektwurzel aufgelöst wird. Das Logo kommt aus den Assets desselben brand-kit-Stands.

Für ein neues Release des brand kits wird im Hackbrettständer-Repository nur `BRAND_VERSION` hochgezählt. Der Briefkopf im brand kit lässt das Anschriftfeld weg, wenn kein `recipient` übergeben wird, und beginnt dann direkt unter der Kopflinie; so dient dieselbe Vorlage auch den Werkstatt- und Kundendokumenten ohne Anschriftfeld.

Implizit ist entschieden, den Briefkopf nicht per Git-Submodul oder als eingecheckte Kopie zu führen, sondern über einen gepinnten Release-Tag beim Bauen zu holen. `BRAND_REPO` bleibt überschreibbar, damit lokale Tests gegen einen Arbeitsstand oder eine andere URL laufen können.

## Konsequenzen

Der Build braucht `git` und Zugriff auf `github.com/suhlig/brand`; in CI ist beides vorhanden. `.cache/` bleibt aus dem Repository heraus. Ein Versionswechsel im `Makefile` macht die abhängigen PDFs neu baubar, weil der neue Tag als Abhängigkeit gilt. Ein neues brand-kit-Release muss als Tag `vX.Y.Z` veröffentlicht sein, bevor die hochgezählte Version gebaut werden kann. Die Dokumente behalten mit `docs/vorlagen/briefkopf.typ` einen stabilen Importpfad, obwohl der Briefkopf selbst nicht mehr im Hackbrettständer-Repository liegt.

## Quelle

`Makefile` (`BRAND_VERSION`, `BRAND_REPO`, `brand`), `docs/vorlagen/briefkopf.typ`, `github.com/suhlig/brand`: `templates/briefkopf.typ`, `README.md`.

## Referenzen

- [Entscheidung 0025](0025-pdf-toolchain-typst-und-schriften.md) — Typst, IBM Plex und gemeinsame Vorlagen.
- [Entscheidung 0027](0027-reproduzierbare-assets-und-releases.md) — reproduzierbare Assets und Releases über GitHub Actions.
