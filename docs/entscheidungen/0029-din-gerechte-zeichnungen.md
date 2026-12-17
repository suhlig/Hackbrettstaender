# Entscheidung 0029: DIN-gerechte Zeichnungen nach DIN 919-1

- **Status:** Angenommen

## Kontext

Die Bauanleitung enthält die beiden Rahmen (HBS-01 und HBS-02) und die Seitenansicht (HBS-03) als eigene Zeichnungsblätter. Die Zeichnungen sollen technisch lesbar und nachvollziehbar sein, nicht nur schematische Illustrationen. Für Holzarbeiten und Möbelbau gibt es mehrere DIN-Normen; gefragt ist die, die für Holzkonstruktionen und Möbelbau gilt.

## Entscheidung

Die maßgebenden Zeichnungen folgen **DIN 919-1:2014-08 (Technische Zeichnungen – Holzverarbeitung – Grundlagen)**. Für Linien, Schrift und Bemaßung gelten die dort in Bezug genommenen Normen: DIN EN ISO 128-2 (Linienarten und -breiten), DIN EN ISO 3098 (Schrift), DIN 406 (Bemaßung) und DIN EN ISO 7200 (Schriftfeld); der Maßstab ist mit 1:5 ein bevorzugter Maßstab nach DIN ISO 5455. Die Zeichnungen sind `docs/rahmen-a.svg`, `docs/rahmen-b.svg` und `docs/seite.svg`, erzeugt von `tools/make_kundenunterlagen.py`, `tools/make_seitenansicht.py` und `tools/din_zeichnung.py`.

Gezeichnet wird in Schwarz auf Weiß mit Liniengruppe 0,5: sichtbare Kanten als breite Volllinie, verdeckte Kanten (Domino-Taschen, Klötze, untere Streben) als schmale Strichlinie, Mittellinien als schmale Strichpunktlinie, angrenzende Teile (Brettauflage) als Strich-Zweipunktlinie. Maßlinien, Maßhilfslinien und Hinweislinien sind schmale Volllinien; Maße werden mit 45°-Schrägstrichen begrenzt, Maßzahlen stehen über der Maßlinie und sind waagerecht oder von rechts lesbar. Maßhilfslinien sind etwa 2 mm von der Kante abgesetzt, Maßlinien etwa 10 mm von der Körperkante entfernt, parallele Maßlinien etwa 8 mm auseinander. Jede Zeichnung hat ein Schriftfeld unten rechts mit Benennung, Zeichnungsnummer, Maßstab, Werkstoff und Blatt.

BenchUp wird für diese Zeichnungen nicht verwendet: Seine Ansichten und Bemaßungen liefern nicht die normgerechten Linienarten, Schrägstrich-Begrenzungen, Schriftfelder und Maßstabstreue, die eine DIN-Zeichnung braucht. Die Zeichnungen entstehen deshalb wie die übrigen Figuren als SVG aus `tools/build_model.py`.

Alle Maßzahlen kommen aus `tools/build_model.py`. `tools/make_masse.py` schreibt daraus `docs/masse.typ`; Bauanleitung, Kundenzeichnung, Einkaufsliste und Etikettenlegende holen ihre angezeigten Zahlen aus dieser Datei, die Zeichnungen und der Aufriss direkt aus den Geometriefunktionen desselben Skripts. So erscheint jede Kennzahl überall gleich gerundet und ändert sich mit einer Änderung nur an einer Stelle.

Implizit ist entschieden, die für den Möbelbau einschlägige Holzbaunorm DIN 919-1 statt einer allgemeinen Maschinenbau- oder Bauzeichnungsnorm zu verwenden, die Rahmenzeichnungen von 1:6 auf den bevorzugten Maßstab 1:5 umzustellen und die frühere rote Markierung der Abklebzone durch eine normgerechte 60-mm-Bemaßung mit Hinweis zu ersetzen.

## Konsequenzen

Die Zeichnungen sind einfarbig und maßhaltig; die drei Blätter sind 150 × 238 mm groß und werden in der Bauanleitung in natürlicher Größe eingebunden, damit der Maßstab 1:5 gilt. Die Maße der Zeichnungen, des 1:1-Aufrisses, des Modells und der Dokumente bleiben nur dann konsistent, wenn alle aus `tools/build_model.py` erzeugt werden. Änderungen an der Bemaßung oder am Schriftfeld erfolgen in `tools/din_zeichnung.py` und werden für alle drei Zeichnungen wirksam.

## Quelle

`README.md`: „Dokumente und Werkstatt“, „Anpassen“, „Dateien“; `Makefile`; `tools/din_zeichnung.py`.
