# Entscheidung 0027: Reproduzierbare Assets und Releases über GitHub Actions

- **Status:** Angenommen

## Kontext

Die erzeugten Dateien sollen einem Release beiliegen. Sie sollen aus den Quellen entstehen und nicht aus einem Entwickler-Arbeitsstand ins Repository gewandert sein. Der Läufer hat BenchUp-CLI, Typst, Pillow und die Schriften nicht vorinstalliert.

## Entscheidung

`make dist` sammelt in `dist/`, was aus den Quellen fertig wird: die gemeinsame `etiketten-legende.pdf` und für jede Variante das BenchUp-Projekt, die Ansichten, die Figuren, die Zeichnungen (beide Rahmen und die DIN-Seitenansicht) und die PDF-Dokumente als `variante-<name>_<datei>`. Dieselbe Sammlung baut `.github/workflows/assets.yml` bei jedem Push auf `main`, bei Pull Requests und von Hand über *Actions → Assets → Run workflow*; bei einem veröffentlichten Release hängt der Workflow sie an das Release.

Der Workflow räumt vorher mit `make clean` auf und lässt alles neu entstehen, damit jede Datei wirklich aus den Quellen kommt und nicht aus dem Repo. Mitgebracht werden muss, was der Läufer nicht hat: die BenchUp-CLI, festgelegt über `BENCHUP_REV` auf einen Commit aus `zerobuck3d/benchup` (die CLI liegt nicht auf crates.io), Typst in der Version aus `TYPST_VERSION`, Pillow und die Schriften IBM Plex – ohne die fallen PDFs und Fußgehrung auf Ersatzschriften zurück.

Implizit ist entschieden, Releases aus einem sauberen, vollständig neu gebauten Stand zu erzeugen, die Tool-Versionen über Umgebungsvariablen zu pinnen und die Asset-Erzeugung in CI statt lokal vor dem Hochladen zu wiederholen. `dist/` und die erzeugten PDFs bleiben deshalb aus dem Repository heraus.

## Konsequenzen

Jeder Release-Anhang ist aus dem jeweiligen Commit und den gepinnten Tool-Versionen reproduzierbar. CI braucht Netzwerkzugriff und die genannten Werkzeuge; Änderungen an `BENCHUP_REV` oder `TYPST_VERSION` sind bewusste Tool-Upgrades. Ein lokal gebautes `dist/` ist nur ein Vorschau-Ergebnis und nicht selbst die Release-Quelle.

## Quelle

`README.md`: „Assets bauen und veröffentlichen“, „Dateien“, `.gitignore`, `Makefile`.

## Referenzen

- [Entscheidung 0032](0032-konstruktionsarten-auflagen-oder-rahmen.md) — `make dist` legt für jede Variante `variante-<name>_<datei>` in `dist/`; der Workflow prüft alle Variantenmodelle und hängt die Dateien an das Release.
