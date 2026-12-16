# Entscheidung 0019: Die `.bup` ist Build-Produkt, nicht bearbeitete Quelldatei

- **Status:** Angenommen

## Kontext

`hackbrettstaender.bup` kann in der BenchUp-App bearbeitet und gespeichert werden. Gleichzeitig soll `make` die Datei aus dem Rezept reproduzierbar neu erzeugen. Beides gleichzeitig als Quelle zu behandeln, würde zu Konflikten führen.

## Entscheidung

`hackbrettstaender.bup` entsteht vollständig aus `build.bup.jsonl` und den Skripten. `make` baut die Datei bei Bedarf neu und überschreibt sie dabei; alles, was nicht aus diesen Quellen stammt, geht verloren.

Das betrifft den App-Zustand: BenchUp speichert die Datei als PNG-Container mit Vorschaubild, Projekt-ID, Viewports und Undo-Verlauf, das CLI schreibt eine reine gzip-Datei. Nach einem Neubau ist die `.bup` deshalb wieder gzip; ein in der App gespeicherter Thumbnail-Stand wird ersetzt. Quelle ist das Rezept, nicht die zuletzt gespeicherte App-Datei.

Die App ab Version 0.7.1 bemerkt eine geänderte Datei selbst und lädt sie neu; hat sie ungespeicherte Änderungen, fragt sie nach und man wählt „Reload from disk“.

Implizit ist entschieden, die interaktive App-Datei als wegwerfbares Build-Ergebnis zu behandeln und App-Zustand zugunsten der Reproduzierbarkeit aus den Quellen zu verlieren.

## Konsequenzen

Bearbeitungen in der App sind nicht dauerhaft und müssen bei Bedarf in die Skripte oder das Rezept übernommen werden. Wer mit der App arbeitet, muss nach einem Neubau mit „Reload from disk“ neu laden. Thumbnail, Projekt-ID, Viewports und Undo-Verlauf gehen bei jedem Neubau verloren.

## Quelle

`README.md`: „Die `.bup` ist ein Build-Produkt“, „Dateien“.
