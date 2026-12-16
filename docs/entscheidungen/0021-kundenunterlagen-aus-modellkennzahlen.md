# Entscheidung 0021: Kundenunterlagen aus Modellkennzahlen statt BenchUp-Ausgaben

- **Status:** Angenommen

## Kontext

Der Kunde braucht eine Zeichnung mit bemaßten Rahmen in ihrer Ebene, Stückliste, Beschlägen und Materialkosten. BenchUp liefert dafür keine bemaßten Einzelzeichnungen; `render` erzeugt nur PNG-Ansichten des ganzen Modells. `get_cut_list` enthält die Modell-Überdeckung, und die Kostenfunktion der App hängt an Geräte-Einstellungen.

## Entscheidung

`docs/kundenzeichnung.pdf` enthält die bei den Rahmen in ihrer Ebene und die Seitenansicht, nach DIN 919-1 bemaßt im Maßstab 1:5, die Stückliste, die Beschläge und die Materialkosten. Die Zeichnungen sind `docs/rahmen-a.svg`, `docs/rahmen-b.svg` und `docs/seite.svg`; erzeugt werden sie zusammen mit `docs/kunden-daten.typ` von `tools/make_kundenunterlagen.py`, `tools/make_seitenansicht.py` und `tools/din_zeichnung.py` aus denselben Kennzahlen wie das Modell (`tools/build_model.py`) und den vorhandenen Bauhaus-Listen. `make kunden` baut alles neu.

Die Zuordnung der Aufgaben ist bewusst geteilt:

- **Stückliste:** BenchUps `get_cut_list` gruppiert gleiche Teile und zählt sie, die Längen enthalten aber die Überdeckung der Verbindungen (A Holm 825,4 statt 825 mm, untere Streben 405,4/321,4 statt 404/320 mm); die Kundenunterlagen nehmen die Fertigmaße aus `tools/build_model.py`.
- **2D-Zeichnung:** Da BenchUp keine bemaßten Einzelzeichnungen liefert, zeichnet `tools/make_kundenunterlagen.py` die Rahmen in ihrer Ebene als SVG.
- **Kosten:** Die App hat eine **Time-&-Cost-Estimates**-Ansicht und rechnet einen Preis, wenn dort Materialpreise und Stundsätze hinterlegt sind; diese Sätze stehen nicht im Projekt. `get_estimate` (CLI/MCP) liefert nur Zeit und Holzliste, keine Kosten. Die Kundenunterlagen nehmen Holz und Beschläge aus `docs/regalstollen-bauhaus.csv` und `docs/beschlaege-bauhaus.csv` und rechnen den Verbrauch als Pauschale.

Implizit ist entschieden, für das Kundendokument einen eigenen Generator auf denselben Kennzahlen aufzusetzen, statt die App-Ausgaben oder eine manuell gepflegte Zeichnung zu verwenden. Preise und Mengen sollen reproduzierbar und belegt sein, nicht von Geräte-Einstellungen abhängen.

## Konsequenzen

`tools/make_kundenunterlagen.py` und `tools/build_model.py` müssen bei Geometrieänderungen gemeinsam gepflegt werden, damit Zeichnung und Modell nicht auseinanderlaufen. Die Kundenunterlagen sind unabhängig von den App-Preisen und vom App-Zustand. Die Zeit steht getrennt im Dokument und wird nicht in Geld umgerechnet (Entscheidung 0022).

## Quelle

`README.md`: „Zeichnung und Kalkulation für den Kunden“, „BenchUp-App: Material, Preise und Leim“.

## Referenzen

- BenchUp [#40: Expose the material/finishing catalog and priced stock assignment to the CLI/MCP](https://github.com/zerobuck3d/benchup/issues/40) — Kostenbasis aus den Bauhaus-Listen, weil Katalogpreise nicht im Projekt und nicht über CLI/MCP verfügbar sind.
