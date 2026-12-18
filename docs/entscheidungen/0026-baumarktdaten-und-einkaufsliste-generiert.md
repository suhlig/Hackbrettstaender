# Entscheidung 0026: Baumarktdaten und Einkaufsliste generiert und aktualisiert

- **Status:** Angenommen

## Kontext

Preise, Gewichte, Produktlinks und der Bestand im Umkreis ändern sich. Die Einkaufsliste für den Marktbesuch soll aus denselben Daten entstehen wie die Kalkulation, aber auch die lokalen Lücken und Werkstattbestände nennen.

## Entscheidung

Preise, Gewichte und der Bestand in den Märkten im Umkreis stehen in `docs/regalstollen-bauhaus.md` und `docs/beschlaege-bauhaus.md`; die Tabellen dort werden von `tools/refresh_bauhaus.py` aus den Produktseiten erzeugt. Dieselben Daten liegen maschinenlesbar als `docs/regalstollen-bauhaus.csv` und `docs/beschlaege-bauhaus.csv` vor, der Bestand je Variante und Markt als `docs/regalstollen-verfuegbarkeit.csv` und `docs/beschlaege-verfuegbarkeit.csv`. `make refresh` bzw. `tools/refresh_bauhaus.py --refresh` lädt fehlende oder veraltete Seiten und Bestände neu; gerade abgerufene Einträge bleiben im Cache.

`docs/einkaufsliste.pdf` ist die Seite zum Mitnehmen für einen Marktbesuch: die drei Stollen, die vier Beschlagposten mit Artikelnummern und Packungsgrößen, Kette, Haken und Ösen, dazu eine Liste dessen, was nur aus dem Werkstattbestand zu prüfen ist. Die Stoppmuttern führt Reutlingen nicht; das Blatt sagt, dass sie zu bestellen sind und was stattdessen im Regal liegt. Mengen und Artikelnummern stammen aus dem Modell und den beiden Bauhaus-Listen, Preis und Marktbestand aus dem Online-Abruf; `make einkauf` baut die Seite neu.

Implizit ist entschieden, die Beschaffungsdaten nicht von Hand zu pflegen, sondern aus den Online-Seiten zu erzeugen und in zwei Formaten zu halten: Markdown für Menschen und CSV für Maschinen und Generatoren. Die Einkaufsliste ist ein eigenes, ablösbares Dokument für die konkrete Marktsituation, kein statischer Anhang.

## Konsequenzen

`make refresh` braucht Netzwerkzugriff und kann Werte ändern, die in die Kalkulation eingehen. Die generierten Tabellen und CSV-Dateien sind die gemeinsame Quelle für Kalkulation, Kundenunterlagen und Einkaufsliste. Lokale Bestandslücken und Werkstattbestand sind bewusst Teil der Einkaufsliste, damit der Marktbesuch realistisch geplant werden kann.

## Quelle

`README.md`: „Zuschnitt“, „Beschläge“, „Einkaufsliste“, „Dateien“.
