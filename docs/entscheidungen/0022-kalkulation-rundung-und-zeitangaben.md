# Entscheidung 0022: Kalkulation, Rundung und getrennte Zeitangaben

- **Status:** Angenommen

## Kontext

Der Kunde bekommt eine Materialkostenschätzung und eine Zeitangabe. Preise sollen belegt und nachvollziehbar sein; die Zeit soll nicht mit einem erfundenen Stundensatz in Geld umgerechnet werden.

## Entscheidung

Die Materialkosten sind 16,80 € Holz (drei Stollen), 2,47 € Beschläge und 12,00 € Verbrauchspauschale, zusammen 31,27 € (Preisstand 12.12.2026; der Verbrauch ist eine Annahme, kein belegter Preis). Die Beschläge sind anteilig aus den Gebinden gerechnet; bei einem einzelnen Ständer kosten die Gebinde zusammen mehr.

Die Kundenschätzung ist nach der Rundungsregel auf **35 €** aufgerundet: immer nach oben, damit der Voranschlag die Einzelposten nicht unterschreitet; die Einzelposten bleiben die belegten Preise. Aufgerundet wird unter 50 € auf 5 €, unter 100 € auf 10 €, unter 500 € auf 50 €, darüber auf 100 € usw.

Die Zeit steht getrennt im Dokument: 10,5 h bisher erfasst, ca. 8 h Fertigung als Erfahrungswert und eine Modellschätzung von 1,2 h Arbeit plus 24 h Trocknung für acht Dominos, drei Schleifgänge (120/180/240) und eine Ölschicht. Sie wird nicht in Geld umgerechnet.

Implizit ist entschieden, Verbrauchsmaterial als Annahme zu kennzeichnen und nicht als belegten Preis auszugeben, die Rundung ausschließlich nach oben vorzunehmen und Arbeit nicht zu monetarisieren. Die Aufrundung schützt davor, dass der Voranschlag unter der Summe der Einzelposten liegt, während die Einzelposten selbst die belegten Preise bleiben.

## Konsequenzen

Der Kunde sieht 31,27 € als Einzelposten-Summe und 35 € als gerundete Schätzung. Die 12,00 € Verbrauchspauschale muss durch echte Belege ersetzt oder bestätigt werden, wenn belastbare Kosten gebraucht werden. Die Zeitangaben stammen aus `docs/zeiterfassung.csv` und der Modellschätzung; ein Stundensatz ist bewusst nicht Teil des Dokuments.

## Quelle

`README.md`: „Zeichnung und Kalkulation für den Kunden“.

## Referenzen

- BenchUp [#40: Expose the material/finishing catalog and priced stock assignment to the CLI/MCP](https://github.com/zerobuck3d/benchup/issues/40) — Grund, warum die Kalkulation auf den belegten Bauhaus-Preisen statt auf App-Katalogpreisen aufsetzt.
