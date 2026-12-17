#import "masse.typ": masse
#set document(title: masse.variante_titel + " – Bauanleitung")
#import "vorlagen/briefkopf.typ": geschaeftsbogen
#show: geschaeftsbogen.with(titel: masse.variante_titel + " – Bauanleitung")
#set par(leading: 0.62em, spacing: 1.05em)
#set heading(numbering: "1.")

#show heading.where(level: 1): set text(size: 13.5pt)
#show heading.where(level: 1): set block(above: 1.3em, below: 0.8em)
#show heading.where(level: 2): set text(size: 11pt, weight: "bold")
#show heading.where(level: 2): set block(above: 1em, below: 0.6em)

#let hinweis(body) = block(
  width: 100%,
  inset: (x: 8pt, y: 6pt),
  radius: 2pt,
  fill: luma(242),
  stroke: (left: 2.5pt + luma(150)),
  body,
)

#let kaestchen() = box(square(size: 7.5pt, stroke: 0.6pt))

#let pruefung(body) = block(above: 0.4em, below: 0.4em, grid(
  columns: (18pt, 1fr),
  align(center + horizon, kaestchen()),
  body,
))

#align(center)[
  #text(size: 22pt, weight: "bold")[#(masse.variante_titel)]
  #v(0.2em)
  #text(size: 13pt)[Bauanleitung]
]

#v(0.4em)
#line(length: 100%, stroke: 0.8pt)
#v(0.8em)

Ein faltbarer X-Bock für ein Hackbrett: zwei geschlossene Rahmen aus gehobeltem Buchenleimholz #(masse.breite) × #(masse.staerke) mm, #(masse.domino_anzahl) Dominos, zwei Bolzen, zwei Auflageklötze. Etwa ein Tag in der Werkstatt, rund 35 € Material.

#figure(
  image("iso.png", width: 62%),
  caption: [Abbildung 1: Rahmen A (#(masse.rahmen_a_b) × #(masse.rahmen_a_h) mm) steht hinten, Rahmen B (#(masse.rahmen_b_b) × #(masse.rahmen_b_h) mm) liegt vorn und klappt zum Transport in B hinein.],
  numbering: none,
)

#table(
  columns: (auto, 1fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Größe*], [*Wert*]),
  [Stellmaß], [#(masse.stellmass_b) × #(masse.stellmass_t) × #(masse.stellmass_h) mm],
  [Rahmen A / B], [#(masse.rahmen_a_b) × #(masse.rahmen_a_h) mm / #(masse.rahmen_b_b) × #(masse.rahmen_b_h) mm],
  [Querschnitt], [#(masse.breite) × #(masse.staerke) mm, aus #(masse.rohbreite) × #(masse.rohstaerke) gehobelt],
  [Kreuzung], [#(masse.kreuzung) mm über dem Boden, 2 × Gewindestange M8],
  [Auflagen], [vorn #(masse.auflage_vorn), hinten #(masse.auflage_hinten) mm, #(masse.auflage_abstand) mm auseinander, Brett etwa #(masse.brett_neigung)° geneigt],
  [Kanten], [Nach dem Verleimen #(masse.kanten_r_text) gerundet; #(masse.kreuzung_scharf) mm um die Kreuzung und die Gehrungsflächen der Füße scharf (abkleben)],
)

#block(above: 0.9em, below: 0.3em, text(size: 13.5pt, weight: "bold")[Inhalt])
#show outline.entry: set text(size: 9.5pt)
#outline(title: none, depth: 1)

= Bevor du anfängst

== Holz

Für einen Ständer aus Neumaterial: #(masse.stollen_anzahl) Regalstollen Buche, #(masse.stock_lang) × #(masse.rohbreite) × #(masse.rohstaerke) mm, zusammen 16,80 €. #if masse.variante == "Variante 2" [Für den aktuellen Bau von zwei Ständern der Variante 2 kommen 4 neue Regalstollen plus der rund 2 m lange Rest aus Variante 1 zum Einsatz; der Einkauf steht in der Einkaufsliste.] else [Vorhandene Reste werden zuerst verwendet; der Einkauf für den aktuellen Bau steht in der Einkaufsliste.] Preise und Bestand: `docs/regalstollen-bauhaus.md`.

== Beschläge und Kleinteile

#table(
  columns: (1fr, auto, auto),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Teil*], [*Menge*], [*Wo*]),
  [Domino #(masse.domino_dicke) × #(masse.domino_len) mm], [#(masse.domino_anzahl)], [vorhanden],
  [Gewindestange M8, 1 m], [1], [Bauhaus, Art. 24579829],
  [Kunststoffscheibe #(masse.scheibe_kunststoff_d) × #(masse.scheibe_bohrung) mm], [1 Packung (8 Stk.)], [Art. 10776932],
  [Unterlegscheibe #(masse.scheibe_aussen_d) × #(masse.scheibe_bohrung) mm], [1 Packung (100 Stk.)], [Art. 10826693],
  [Stoppmutter M8, DIN 985, A4], [1 Packung (100 Stk.)], [Art. 30585133],
  [Kette, #(masse.kette_glied)-mm-Glieder, etwa #(masse.kette_len) mm], [1], [Eisenwaren],
  [Karabinerhaken oder offener Haken], [1], [Eisenwaren],
  [Ringschraube oder Ösenschraube Ø 4 × 40], [2], [Eisenwaren],
)

Produktlinks, Preise und Bestand: `docs/beschlaege-bauhaus.md`. Rund 2,50 € Beschläge je Ständer. #if masse.variante == "Variante 2" [Für den aktuellen Bau von zwei Ständern sind die Beschläge, Kette und Muttern bereits eingekauft.]

== Werkzeug

- Dominofräse DF 500, Fräser #(masse.domino_dicke) mm, Queranschlag
- Kreissäge mit Winkelanschlag, Blatt um #(masse.saege_a)° und #(masse.saege_b)° schwenkbar
- Oberfräse mit Rundungsfräser *#(masse.kanten_r_text)*
- Bohrmaschine, #(masse.loch_dm)-mm-Holzbohrer
- Vier lange Schraubzwingen, Anschlagwinkel, Maßband, Bleistift
- Feile, Schleifpapier 180 und 240, Holzöl
- 13er Schlüssel oder Ratsche für M8

= Aushobeln

Die Stollen auf #(masse.breite) × #(masse.staerke) mm aushobeln. Krumme oder verdrehte Stollen aussortieren.

= Zuschnitt

#table(
  columns: (1fr, auto, auto, auto),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Teil*], [*Länge*], [*Querschnitt*], [*Stück*]),
  [Traverse A, oben], [#(masse.rahmen_a_b) mm], [#(masse.breite) × #(masse.staerke) mm], [1],
  [Riegel A, unten zwischen den Holmen], [#(masse.riegel_a_len) mm], [#(masse.breite) × #(masse.staerke) mm], [1],
  [Holm A, links und rechts], [#(masse.holm_a) mm], [#(masse.breite) × #(masse.staerke) mm], [2],
  [Traverse B, oben], [#(masse.rahmen_b_b) mm], [#(masse.breite) × #(masse.staerke) mm], [1],
  [Riegel B, unten zwischen den Holmen], [#(masse.riegel_b_len) mm], [#(masse.breite) × #(masse.staerke) mm], [1],
  [Holm B, links und rechts], [#(masse.holm_b) mm], [#(masse.breite) × #(masse.staerke) mm], [2],
  [Klötze, aus demselben Stollen], [#(masse.klotz) × #(masse.klotz) mm], [#(masse.breite) × #(masse.staerke) mm], [2],
)

Aufteilung der zehn Teile eines Ständers aus Neumaterial auf #(masse.stollen_anzahl) Stollen, jeweils erst ein Ende putzen:

- Stollen 1: #(masse.holm_a_roh) (Holm A, #(masse.holm_a) + #(masse.gehrung_zugabe_a) mm Gehrung) + #(masse.holm_b_roh) (Holm B, #(masse.holm_b) + #(masse.gehrung_zugabe_b) mm Gehrung) + #(masse.rahmen_b_b) (Traverse B)
- Stollen 2: #(masse.holm_a_roh) (Holm A) + #(masse.holm_b_roh) (Holm B) + #(masse.riegel_b_len) (Riegel B)
- Stollen 3: #(masse.rahmen_a_b) (Traverse A) + #(masse.riegel_a_len) (Riegel A) + 2 × #(masse.klotz) (Klötze)

Der Plan gilt für einen Ständer aus Neumaterial. Wer mehrere Ständer baut oder Reste aus einem früheren Bau hat, verteilt die Teile gemeinsam; der aktuelle Zuschnitt steht in der Einkaufsliste.

#if masse.variante == "Variante 2" [
  #hinweis[
    *Aktueller Bau: zwei Ständer der Variante 2.* Beide Sätze gemeinsam auf den vorhandenen 2-m-Rest aus Variante 1 und vier neue Stollen verteilen; gerechnet mit 20 mm Putz je Stollen (10 mm je Ende) und 5 mm Sägekerbe je Schnitt, bleiben rund 1,38 m Reserve:
    - Rest 2 m: #(masse.holm_b_roh) (Holm B) + #(masse.holm_a_roh) (Holm A) = 1781 mm
    - neu 1: #(masse.holm_b_roh) + #(masse.holm_b_roh) + #(masse.rahmen_b_b) (Traverse B) = 2285 mm
    - neu 2: #(masse.holm_a_roh) + #(masse.holm_a_roh) + #(masse.riegel_b_len) (Riegel B) + #(masse.klotz) (Klotz) = 2183 mm
    - neu 3: #(masse.holm_b_roh) + #(masse.holm_a_roh) + #(masse.riegel_a_len) (Riegel A) + #(masse.klotz) (Klotz) = 2131 mm
    - neu 4: #(masse.rahmen_b_b) (Traverse B) + #(masse.riegel_b_len) (Riegel B) + 2 × #(masse.rahmen_a_b) (Traverse A) + #(masse.riegel_a_len) (Riegel A) + 2 × #(masse.klotz) (Klötze) = 2036 mm
  ]
]

Teile beschriften: A oder B, an den Holmen das Fußende und die Neigung (A hinten #(masse.saege_a)°, B vorn #(masse.saege_b)°). Die Längen in der Tabelle sind die Fertigmaße; die Gehrung wird direkt auf dieses Maß geschnitten. Rohlängen und Aufteilung enthalten die Gehrungszugabe.

Die Rahmenzeichnungen stehen im Anhang.

= Ecken: Dominos

Jede der #(masse.domino_anzahl) Ecken ist ein stumpfer Stoß mit einem Domino #(masse.domino_dicke) × #(masse.domino_len) mm, je #(masse.domino_einbind) mm in beiden Teilen. Der Domino steht in der Rahmenebene: längs in den Holmen, quer in den Riegeln.

- In der #(masse.staerke)-mm-Dicke mittig: #(masse.halb_staerke) mm von jeder Fläche, #(masse.domino_dicke) mm Fleisch je Seite.
- In der #(masse.breite)-mm-Richtung mittig: Schlitzmitte #(masse.domino_breite) mm von jeder Kante, Schlitzbreite #(masse.domino_breite) mm.
- Oben: Schlitzmitte je #(masse.domino_einbind) mm vom Traversenende und von der Holmstirnfläche.
- Unten: Schlitzmitte #(masse.domino_einbind) mm über der Riegelunterkante, am Holm hinten #(masse.riegel_a_domino) mm, vorn #(masse.riegel_b_domino) mm über dem Fußende.

+ Mittellinien anreißen, DF 500 mit #(masse.domino_dicke)-mm-Fräser, Tiefe #(masse.domino_tiefe) mm, Anschlag #(masse.halb_staerke) mm, Queranschlag auf die angerissene Linie.
+ Je Ecke einen der beiden Schlitze auf „breit“ fräsen.
+ Alle acht Ecken trocken stecken und prüfen: Die Rahmen müssen sich ohne Nachdruck schließen, die Kanten bündig stehen.

= Probelauf

Jeden Rahmen trocken stecken und die Diagonalen messen: Rahmen A #(masse.diagonal_a) mm, Rahmen B #(masse.diagonal_b) mm. Abweichungen vor dem Leimen korrigieren.

= Füße

Die unteren Holmenden auf Gehrung sägen: Sägeblatt #(masse.saege_a)° (Rahmen A) bzw. #(masse.saege_b)° (Rahmen B); kurze Seite Holm A #(masse.holm_a) mm, Holm B #(masse.holm_b) mm. Die Gehrungsflächen liegen im Ständer waagerecht auf (Abbildung 4).

= Verleimen

Rahmen für Rahmen leimen: D3-Leim in die Schlitze und auf die Stirnflächen, Zwingen an jeder Ecke setzen, Diagonalen wie beim Probelauf kontrollieren. Leimreste feucht abwischen. Mindestens 30 Minuten abbinden lassen.

= Verbindungen verputzen

Nach dem Abbinden Leimreste und Überstand an den Stoßfugen bündig verputzen. Die Rahmenflächen müssen eben sein, bevor die Kanten gerundet werden.

= Kanten runden

Nach dem Verleimen alle Längskanten mit *#(masse.kanten_r_text)* fräsen, auch über die Stoßfugen hinweg.

#hinweis[
  *Abkleben:* Nur zwei Zonen bleiben scharf: je Holm die beiden Innenkanten *#(masse.kreuzung_scharf) mm um die Kreuzung* (#(masse.kreuzung_halb) mm nach jeder Seite) und die Gehrungsflächen der Füße. Vor dem Fräsen abkleben, danach nur entgraten. In den Ecken mit Feile und 180er Papier nacharbeiten.
]

= Kreuzung bohren

Beide Rahmen in Gebrauchsstellung zusammenstellen: Rahmen A mit #(masse.spalt) mm Abstand neben B, Auflagen *#(masse.auflage_abstand) mm* auseinander; Kontrolle Kreuzungshöhe #(masse.kreuzung) mm über der Bank. In dieser Stellung mit Zwingen und einer Querleiste fixieren.

Auf der Außenseite eines Holms den Kreuzungspunkt anreißen – mittig in der #(masse.staerke)-mm-Fläche (#(masse.halb_staerke) mm von jeder Kante) – und waagerecht durch beide Rahmen bohren: #(masse.loch_dm)-mm-Bohrer, *exakt im rechten Winkel zur Holmfläche*, durch #(masse.breite) + #(masse.spalt) + #(masse.breite) = #(masse.bohrlaenge) mm. Auf der Gegenseite in gleicher Höhe wiederholen.

= Schleifen und ölen

Leimreste entfernen. Mit 180er, dann 240er Papier schleifen. Holzöl dünn auftragen, Bohrlöcher aussparen. 24 Stunden trocknen lassen.

= Beschläge montieren

+ Gewindestange auf #(masse.bolzen_len) mm kürzen, Grat entfernen.
+ Von außen aufstecken: Unterlegscheibe #(masse.scheibe_aussen_d) mm, Holm A, Kunststoffscheibe #(masse.scheibe_kunststoff_d) mm im Spalt, Holm B, Unterlegscheibe #(masse.scheibe_aussen_d) mm, Stoppmutter, Stoppmutter.
+ Die erste Mutter so weit anziehen, dass sich die Rahmen von Hand drehen; die zweite kontern. Beide Kreuzungen gleich einstellen.

= Kette mit Haken

+ Je eine Ösenschraube mittig in die Außenfläche der unteren Streben, etwa 25 mm über der Auflage.
+ Kette an einer Öse befestigen, am anderen Ende durch die Öse führen und den Haken in ein Glied einhängen. Das gewählte Glied bestimmt die Öffnung; jede Gliedlänge verändert sie um etwa 1–1,5°.

= Aufstellen und prüfen

#pruefung[Der Ständer steht auf vier Füßen und kippelt nicht.]
#pruefung[Die Auflagen sind #(masse.auflage_abstand) mm auseinander, das Brett liegt vorn etwa #(masse.brett_neigung)° tiefer.]
#pruefung[Die Rahmen drehen sich ohne Werkzeug ineinander, nichts schleift.]
#pruefung[Beide Stoppmuttern sind gekontert und sitzen fest.]
#pruefung[Die Kette hält die Öffnung.]

= Klappen und Transport

Kette aushängen, Rahmen A um die Bolzen in die Öffnung von Rahmen B drehen. Das Paket ist etwa #(masse.paket_dicke) mm dick.

= Wenn etwas klemmt

#table(
  columns: (1fr, 1.4fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Beobachtung*], [*Ursache und Abhilfe*]),
  [Der Ständer kippelt], [Fußgehrung sitzt schief; nachschleifen oder Filzgleiter unterlegen],
  [Die Rahmen drehen schwer], [Stoppmutter zu fest; lösen, einstellen, kontern],
  [Beim Klappen wandert der Spalt], [Löcher nicht parallel; wenn über 1 mm, auf 9 mm aufbohren],
  [Der Rahmen ist verzogen], [Diagonale messen; nur beim Leimen über die Zwingen korrigieren],
  [Das Brett wackelt], [Auflagen nicht parallel oder Rahmen verzogen; Filzgleiter ausgleichen],
  [Die Kette hält nicht], [Haken in ein weiteres Glied einhängen],
)

#pagebreak()

= Anhang

== Maße auf einen Blick

#table(
  columns: (auto, 1fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Größe*], [*Wert*]),
  [Stellmaß (B × T × H)], [#(masse.stellmass_b) × #(masse.stellmass_t) × #(masse.stellmass_h) mm],
  [Rahmen A außen], [#(masse.rahmen_a_b) × #(masse.rahmen_a_h) mm],
  [Rahmen B außen], [#(masse.rahmen_b_b) × #(masse.rahmen_b_h) mm],
  [Alle Bauteile], [#(masse.breite) × #(masse.staerke) mm],
  [Kreuzungshöhe], [#(masse.kreuzung) mm über dem Boden],
  [Auflagen], [vorn #(masse.auflage_vorn) mm, hinten #(masse.auflage_hinten) mm, #(masse.auflage_abstand) mm auseinander],
  [Neigung der Rahmen], [vorn #(masse.neigung_b)°, hinten #(masse.neigung_a)° (Sägeblatt #(masse.saege_b)°/#(masse.saege_a)°, Öffnung etwa #(masse.oeffnung)°)],
  [Neigung der Auflage], [etwa #(masse.brett_neigung)°, vorn tiefer],
  [Vordere Auflage], [2 Klötze #(masse.klotz) × #(masse.klotz), innen unter der oberen Traverse],
  [Untere Streben], [Rahmen B UK #(masse.riegel_b_uk) mm, Rahmen A UK #(masse.riegel_a_uk) mm über dem Fuß (im Ständer #(masse.riegel_a_licht) mm über dem Boden)],
  [Füße], [vorn #(masse.saege_b)° / hinten #(masse.saege_a)° gesägt (Rahmenneigung #(masse.neigung_b)°/#(masse.neigung_a)°), etwa #(masse.fuss_breite) × #(masse.fuss_tiefe) mm Auflage],
  [Standfläche], [rund #(masse.stand_tiefe_rund) mm tief, vier Füße],
  [Kanten], [Nach dem Verleimen #(masse.kanten_r_text) gerundet; #(masse.kreuzung_scharf) mm um die Kreuzung und die Gehrungsflächen der Füße scharf (abkleben)],
)

== Quellen

- Holz: Regalstollen Buche #(masse.stock_lang) × #(masse.rohbreite) × #(masse.rohstaerke) mm, Bauhaus, 5,60 € je Stück, auf #(masse.breite) × #(masse.staerke) mm gehobelt – `docs/regalstollen-bauhaus.md`
- Beschläge mit Produktlinks und Bestand je Markt – `docs/beschlaege-bauhaus.md`
- Modell und Ansichten – `hackbrettstaender.bup`, `docs/iso.png`, `docs/seite.svg`, `docs/front.png`
- Aufbau von Null – `tools/build_model.py` erzeugt `build.bup.jsonl`, danach `tools/add_dominoes.py` für die acht Dominos

Die Zeichnungen folgen am Ende des Anhangs als eigene Blätter.

#page(width: 150mm, height: 238mm, margin: 0pt, header: none, footer: none, numbering: none)[
  #image("rahmen-a.svg", width: 150mm, height: 238mm)
]

#page(width: 150mm, height: 238mm, margin: 0pt, header: none, footer: none, numbering: none)[
  #image("rahmen-b.svg", width: 150mm, height: 238mm)
]

#pagebreak()
#figure(
  image("fussgehrung.png", width: 80%),
  caption: [Abbildung 4: Holmende isometrisch. Sägeblatt #(masse.saege_b)° (vorn) bzw. #(masse.saege_a)° (hinten); Rahmenneigung #(masse.neigung_b)° bzw. #(masse.neigung_a)°.],
  numbering: none,
)

#page(width: 150mm, height: 238mm, margin: 0pt, header: none, footer: none, numbering: none)[
  #image("seite.svg", width: 150mm, height: 238mm)
]
