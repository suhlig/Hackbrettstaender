# Entscheidung 0020: BenchUp-App-Einstellungen sind kein Teil des Builds

- **Status:** Angenommen

## Kontext

Ein Teil der Funktionen von BenchUp ist nur in der App verfügbar oder speichert Geräte-Einstellungen statt Projektdaten. Nach einem Neuaufbau aus dem Rezept sind diese Einstellungen nicht automatisch wieder da.

## Entscheidung

Die App-Preise sind Geräte-Einstellungen, keine Projektdaten. `get_estimate` (CLI/MCP) liefert deshalb nur Zeit und Holzliste. Der Materialkatalog, das Finish-Produkt und der Leim werden in der App gesetzt:

- **Settings → Material:** Currency EUR; Holzstollen 18 × 40 × 2500 mm, 5,60 €/Stück; Finish-Produkt Holzöl mit Gebindepreis und Reichweite (m² pro Gebinde pro Anstrich).
- **Material zuweisen:** beide Rahmen auswählen → Inspector → Materials → den Katalog-Stollen wählen, nicht „Project material“. Ohne diese Zuordnung zählt die App keine Holzfläche und keinen Preis.
- **Leim:** beide Rahmen auswählen → Tools → Glue Selected Contact Surfaces. Das Leimwerkzeug gibt es nur in der App, nicht im CLI/MCP.
- **Zuschnitt:** Das Panel rechnet 2 Stollen (11,20 €); der tatsächliche Zuschnitt braucht drei Stollen (16,80 €), wobei vom dritten rund 2 m übrig bleiben (Entscheidung 0030). Die Gehrungszugabe, das Putzen und die Sägekerben sind nicht im Modell, was als #41 nachverfolgt wird.

Mit dem eingerichteten Materialkatalog zeigt das Panel **11,20 € (partial)** für zwei Stollen, **1 h 12 min** Arbeit und **24 h 0 min** Trocknung (acht Dominos, Schleifen 120/180/240, eine Ölschicht). „partial“ heißt, dass Beschläge und Verbrauchsmaterial nicht im Modell stehen. Die Kundenkalkulation nutzt die belegten Bauhaus-Preise und rechnet drei Stollen, damit sie den tatsächlichen Bedarf abbildet.

`tools/set_finish.py` ist der einzige Teil davon, der im Build steckt. Materialzuordnung und Leim sind App-Änderungen und überleben `make` nicht; für das Kundendokument sind sie nicht nötig.

Implizit ist entschieden, die nicht reproduzierbaren App-Einstellungen als manuellen, dokumentierten Zusatzschritt zu akzeptieren, statt die Berechnung des Modells zur Grundlage der Kundenkalkulation zu machen; die fehlenden Funktionen werden upstream als Feature-Requests geführt.

## Konsequenzen

Nach jedem Neuaufbau in der App müssen Materialzuordnung, Katalog und Leim manuell gesetzt werden, wenn man die App-Preise oder das Leimwerkzeug nutzen will. Die `.bup` im Repo enthält diese Geräte-Einstellungen nicht. Für Kundendokument und Werkstatt gelten die dokumentierten Bauhaus-Preise und drei Stollen. Die Lücken in BenchUp sind als Issues #39–#41 nachverfolgt.

## Quelle

`README.md`: „Zeichnung und Kalkulation für den Kunden“, „BenchUp-App: Material, Preise und Leim“.

## Referenzen

- BenchUp [#39: Expose wood glue (apply to selected contact surfaces, per-face) to the CLI/MCP](https://github.com/zerobuck3d/benchup/issues/39) — Leimwerkzeug nur in der App, nicht reproduzierbar über das Rezept.
- BenchUp [#40: Expose the material/finishing catalog and priced stock assignment to the CLI/MCP](https://github.com/zerobuck3d/benchup/issues/40) — Materialkatalog, Preise und Finish-Produkt sind Geräte-Einstellungen statt Projektdaten.
- BenchUp [#41: Per-board cut/workshop allowance for gehrung/trim in get_cut_list and the Cutting Plan](https://github.com/zerobuck3d/benchup/issues/41) — fehlende Rohmaß-/Gehrungszugabe im Cutting Plan; im gebauten Ständer reichten zwei Stollen nicht; der dritte blieb mit rund 2 m Rest.
