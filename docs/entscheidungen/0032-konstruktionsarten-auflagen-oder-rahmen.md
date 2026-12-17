# Entscheidung 0032: Konstruktionsarten – Auflagen vorgeben oder Rahmenmaße und Lochmitte vorgeben

- **Status:** Angenommen

## Kontext

Variante 2 des Ständers folgt einer leicht veränderten Konstruktionsmethode: Die Rahmenmaße und die Mitte der Bohrung sind bereits festgelegt, das Material bleibt gleich. Bisher rechnet `tools/build_model.py` die Rahmenhöhen und die Lochabstände aus den Auflagenhöhen, dem Auflagenabstand und der gewählten Seitenvorgabe aus (Entscheidung 0003, Entscheidung 0004, Entscheidung 0018); die Öffnung und die Auflagenstellung sind dabei Vorgaben der Geometrie.

In der zweiten Ausführung sind Breite und Länge der Rahmen sowie die Lage der Bohrung auf jedem Holm vorgegeben: Die Kettenmaße Fußmitte bis Lochmitte und Lochmitte bis Oberkante legen die Rahmenlänge und die Lochmitte fest. Damit kehrt sich die Richtung um: Was bisher aus der Stellgeometrie berechnet wurde, ist jetzt Vorgabe; was bisher vorgegeben war, wird berechnet. Der Öffnungswinkel bleibt variabel und wird über die Kette eingestellt (Entscheidung 0013).

Das Projekt soll beide Konstruktionsarten aus derselben Quelle für Geometrie, Zeichnungen, Dokumente und Etiketten bedienen können, ohne Skripte, Rezepte oder Vorlagen zu duplizieren. Variante 1, die bereits gebaute Ausführung, muss unverändert bleiben.

## Entscheidung

`tools/build_model.py` bekommt eine Kennzahl `KONSTRUKTIONSART` mit zwei Werten:

- `"auflagen"` ist der Standard und entspricht dem bisherigen Verhalten. `AUFLAGE_VORN`, `AUFLAGE_HINTEN` und `AUFLAGE_ABSTAND` legen die Auflagepunkte fest; `SEITENVORGABE` wählt das führende Seitenmaß, aus dem der Fußversatz folgt. Rahmenwinkel, Rahmenhöhen, Holmzuschnitt und Lochabstände werden daraus berechnet.
- `"rahmen"` kehrt die Rolle um. Vorgegeben sind die Rahmenbreiten (`RAHMEN_HINTEN_BREITE` und `STAND_BREITE` beziehungsweise `RAHMEN_VORN_BREITE`) sowie je Rahmen zwei Kettenmaße entlang der Holmmitte: `LOCH_ABSTAND_HINTEN`/`LOCH_ABSTAND_VORN` als Abstand von der Fußmitte bis zur Lochmitte und die neuen Kennzahlen `LOCH_ABSTAND_OBEN_HINTEN`/`LOCH_ABSTAND_OBEN_VORN` als Abstand von der Lochmitte bis zur Oberkante. Die Lochmitte ist damit auf jedem Holm festgelegt, und die Rahmen sind starre, in Länge und Lochlage vorgegebene Bauteile.

In der Konstruktionsart `"rahmen"` werden alle übrigen Maße der Seitenansicht abgeleitet: Rahmenneigungen und Sägeblattwinkel, beide Auflagenhöhen (einschließlich der rechten Höhenlinie), Auflagenabstand, Lochhöhe, Standtiefe, Brettneigung sowie Rahmenhöhen und Zuschnittlängen. Der Öffnungswinkel ist keine konstruktive Vorgabe der Rahmen, sondern bleibt variabel und wird in der Werkstatt über die Kette eingestellt; die starren Rahmen mit fester Lochmitte haben genau diesen einen freien Stellparameter, und für die Darstellung in Modell und Zeichnungen werden die übrigen Maße zu einer gewählten Stellung berechnet.

Beide Konstruktionsarten nutzen denselben Rechenweg für die Seitenansicht und dieselbe Ausgabestruktur. Die Konstruktionsart bestimmt nur, welche Kennzahlen vorgegeben sind und welcher skalare Parameter (Fußversatz beziehungsweise Öffnung) aus der Vorgabe bestimmt wird; alle Zeichnungen, Dokumente, Zuschnitt- und Etikettenangaben holen ihre Werte weiterhin aus den berechneten Daten und nicht aus den Eingabekonstanten. Die Prüfung der Varianten-TOML wird konstruktionsartabhängig: In `"rahmen"` sind die nun abgeleiteten Stellmaße und in `"auflagen"` die neuen Rahmenketten-Kennzahlen als Eingabe unzulässig.

## Konsequenzen

Variante 2 nennt in ihrer Delta-Datei `varianten/2.toml` `KONSTRUKTIONSART = "rahmen"`, die abweichenden Rahmenbreiten und die vier Kettenmaße; Material, Beschläge und alle abgeleiteten Maße folgen aus derselben Quelle wie bei Variante 1. Variante 1 (`varianten/1.toml`) und der Standard-Build bleiben unverändert, weil `"auflagen"` der Standard ist.

Änderungen an den Kettenmaßen wirken jetzt unmittelbar auf Rahmenwinkel, Auflagenhöhen, Auflagenabstand, Standtiefe und Zuschnitt. Wird der Öffnungswinkel über die Kette verstellt, ändern sich die abgeleiteten Auflagenmaße entsprechend mit; die Dokumente zeigen jeweils die Werte der dargestellten Stellung. Beide Konstruktionsarten müssen im Build geprüft und in der Dokumentation der Kennzahlen getrennt beschrieben werden. `make dist` baut die gemeinsame `etiketten-legende.pdf` und für jede Variante die Dateien als `dist/variante-<name>_<datei>`; der CI-Workflow prüft alle Variantenmodelle und hängt diese Dateien an das Release.

## Quelle

Handschriftlich geändertes Blatt „Zweiter Hackbrettständer Maße“; `tools/build_model.py`; `README.md`: „Anpassen“, „Varianten“.

## Referenzen

- [Entscheidung 0003](0003-rahmenmasse-und-klappbarkeit.md) — Rahmen A und B, Klappbarkeit und Rahmenbreiten.
- [Entscheidung 0004](0004-auflagen-neigung-und-gekoppelte-geometrie.md) — bisherige gekoppelte Geometrie aus Auflagen und Seitenvorgabe.
- [Entscheidung 0013](0013-oeffnungsbegrenzung-mit-kette.md) — verstellbare Kette als Öffnungsbegrenzung.
- [Entscheidung 0018](0018-parametrisches-modell-und-rezept-als-quelle.md) — Rezept und `tools/build_model.py` als gemeinsame Quelle.
- [Entscheidung 0027](0027-reproduzierbare-assets-und-releases.md) — Asset-Sammlung und Release-Anhang; jetzt mit Dateien je Variante.
- [Entscheidung 0031](0031-varianten-als-delta-dateien.md) — Varianten als Delta-Dateien in TOML.
