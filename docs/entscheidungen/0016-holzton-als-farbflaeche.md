# Entscheidung 0016: Holzton als einfarbiger Ersatz für die Textur

- **Status:** Angenommen

## Kontext

BenchUp kann keine Bildtexturen auf Materialien legen, sondern Flächen nur einfarbig einfärben. Die Renderings sollen trotzdem nach Buchenholz aussehen.

## Entscheidung

Die Bretter sind im Modell in einem warmen Buchenton eingefärbt (RGB 208/168/150), der aus der Oberfläche der Regalstollen entnommen ist. Die Textur liegt als `docs/buche-textur.jpg` im Repo. Der Farbton steht stellvertretend für die Maserung; nach dem Ölen wird das Holz etwas kräftiger und röter als im Render.

Damit der Ton in BenchUp sichtbar ist, muss die Flächendarstellung (**face style**) auf **Shaded** stehen. In der Voreinstellung **Materials** färbt BenchUp die Flächen nach ihrem Material; das selbst angelegte Stollen-Material hat keine eigene Farbe und erscheint dann als violetter Platzhalter. Die Einstellung lässt sich nicht über das Rezept setzen, sondern nur in der App oder direkt als `display.face_style` in der `.bup`-Datei. `tools/set_display.py` setzt nach dem Neuaufbau Anzeige-Einheit (mm) und Flächendarstellung (Shaded).

Implizit ist entschieden, eine aus dem Foto entnommene Referenzfarbe als Näherung zu verwenden und die nötige Anzeigeeinstellung per Nachbereitungsskript zu setzen, weil das Rezept sie nicht ausdrücken kann.

## Konsequenzen

Ohne `set_display.py` erscheinen die eingefärbten Bretter als violette Platzhalter. Der Render gibt die Maserung nicht wieder; die Texturdatei bleibt die Referenz für den Farbton. Die Anzeige-Einstellung ist App-Zustand und kein Projektinhalt im engeren Sinn.

## Quelle

`README.md`: „Holzton“, „Dateien“, „Annahmen und offene Punkte“.
