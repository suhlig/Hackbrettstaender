# Entscheidung 0031: Varianten als Delta-Dateien in TOML

- **Status:** Angenommen

## Kontext

Es soll eine zweite Ausführung des Ständers mit leicht geänderten Maßen entstehen, ohne Skripte, Rezept, Typst-Vorlagen oder Modell zu duplizieren. Die Geometrie rechnet bereits `tools/build_model.py` aus wenigen Kennzahlen aus (Entscheidung 0018, Entscheidung 0004); bisher waren die Standardwerte im Skript die einzige Quelle.

## Entscheidung

Eine Variante ist eine TOML-Datei unter `varianten/<name>.toml` und nennt nur die Kennzahlen, die von den Standardwerten in `tools/build_model.py` abweichen. Variante 1 ist als `varianten/1.toml` festgehalten; ihre Kennzahlen entsprechen den Standardwerten, und ein Build mit dieser Variante ergibt denselben Stand. Variante 2 (`varianten/2.toml`) nutzt die Konstruktionsart `"rahmen"` nach Entscheidung 0032.

```toml
# varianten/3.toml
AUFLAGE_VORN = 700.0
STAND_BREITE = 470.0
```

- **Format:** TOML, weil die Datei von Hand gepflegt wird und Kommentare erlaubt; `tomllib` ist ab Python 3.11 in der Standardbibliothek und der CI-Build nutzt Python 3.13. JSON bleibt das Format für maschinell erzeugte Dateien wie das Rezept und die Typst-Daten. YAML bräuchte eine zusätzliche Abhängigkeit, CSV und INI passen nicht zu typisierten Schlüssel-Wert-Paaren.
- **Auswahl:** `HBS_VARIANTE=<name>` wählt die Variante für den Build und alle Generatoren; `tools/variante.py` liest die Delta-Datei und liefert die Ausgabepfade. Ohne die Variable bleibt der Standard-Build unverändert in `docs/` und `hackbrettstaender.bup`.
- **Prüfung:** Unbekannte Kennzahlen, der abgeleitete Wert `RAHMEN_VORN_BREITE` (folgt aus `STAND_BREITE`), falsche Typen, nicht positive Zahlen und ein ungültiges `SEITENVORGABE` brechen den Build mit klarer Meldung ab.
- **Ausgabe:** Eine Variante baut vollständig nach `varianten/<name>/` mit Rezept, `hackbrettstaender.bup` und dem Spiegel `docs/`. Die Typst-Quellen und Vorlagen aus `docs/` werden beim Bauen in den Variantenordner kopiert; sie bleiben dieselbe Quelle und werden nicht gepflegt. Varianten-Ausgaben sind erzeugt und in `.gitignore` ausgenommen.
- **Bedienung:** `make VARIANTE=<name>` oder `make variante NAME=<name>` baut alles, `make check VARIANTE=<name>` prüft das Modell, `make clean VARIANTE=<name>` löscht nur die Variantenausgabe. Der Standard-Build und `make dist` ohne `VARIANTE` bleiben unverändert.

## Konsequenzen

Eine neue Variante besteht nur aus einer kurzen TOML-Datei mit den abweichenden Kennzahlen; Geometrie, Zeichnungen, Etiketten, Zeichnungsdaten und Kalkulation kommen weiterhin aus einer Quelle. Änderungen an `tools/build_model.py` oder an gemeinsamen Typst-Vorlagen wirken beim nächsten Varianten-Build mit. Die Variantenausgaben liegen außerhalb des eingecheckten Standardstands und werden nicht mitversioniert.

## Quelle

`README.md`: „Varianten“, „Anpassen“; `Makefile`: Ziele mit `VARIANTE`.

## Referenzen

- [Entscheidung 0018](0018-parametrisches-modell-und-rezept-als-quelle.md) — Rezept und `tools/build_model.py` als Quelle; die Standardwerte bleiben dort.
- [Entscheidung 0004](0004-auflagen-neigung-und-gekoppelte-geometrie.md) — Kennzahlen und gekoppelte Geometrie, die Varianten überschreiben können.
