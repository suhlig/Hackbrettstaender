#import "masse.typ": masse
#set document(title: masse.variante_titel + " – Zeichnung, Stückliste und Materialkosten")
#import "vorlagen/briefkopf.typ": geschaeftsbogen
#show: geschaeftsbogen.with(titel: masse.variante_titel + " – Zeichnung, Stückliste und Materialkosten")
#set par(leading: 0.62em, spacing: 1.05em)
#set heading(numbering: "1.")

#show heading.where(level: 1): set text(size: 13.5pt)
#show heading.where(level: 1): set block(above: 1.3em, below: 0.8em)
#show heading.where(level: 2): set text(size: 11pt, weight: "bold")
#show heading.where(level: 2): set block(above: 1em, below: 0.6em)

#import "kunden-daten.typ": *

#let hinweis(body) = block(
  width: 100%,
  inset: (x: 8pt, y: 6pt),
  radius: 2pt,
  fill: luma(242),
  stroke: (left: 2.5pt + luma(150)),
  body,
)

#let rahmen_a = rahmen.at(0)
#let rahmen_b = rahmen.at(1)

#align(center)[
  #text(size: 22pt, weight: "bold")[#(masse.variante_titel)]
  #v(0.2em)
  #text(size: 13pt)[Zeichnung, Stückliste und Materialkosten]
]

#v(0.4em)
#line(length: 100%, stroke: 0.8pt)
#v(0.8em)

Für ein Hackbrett: ein faltbarer X-Bock aus zwei geschlossenen Rechteckrahmen aus Buchenleimholz. Rahmen A steht hinten, ist schmaler und höher; Rahmen B steht vorn, ist breiter und trägt die vordere Auflage auf zwei Klötzen. An den Kreuzungspunkten halten zwei M8-Bolzen die Rahmen zusammen; zum Transport liegt A in der Öffnung von B.

Die bemaßten Zeichnungen von der Seitenansicht und den beiden Rahmen stehen am Ende des Dokuments im Anhang. Danach folgen die Erläuterungen zu den Rahmen, die Stückliste, die Beschläge, die Materialkosten und die erfasste Arbeitszeit.

#figure(
  image("iso.png", width: 70%),
  caption: [Aufgebaut: Rahmen B vorn, Rahmen A hinten, dazwischen die zwei Bolzen.],
)

#table(
  columns: (auto, 1fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Größe*], [*Wert*]),
  [Stellmaß (B × T × H)], [#(masse.stellmass_b) × #(masse.stellmass_t) × #(masse.stellmass_h) mm],
  [Rahmen A / B], [#rahmen_a.breite × #rahmen_a.hoehe mm / #rahmen_b.breite × #rahmen_b.hoehe mm],
  [Querschnitt], [#(masse.breite) × #(masse.staerke) mm, aus #(masse.rohbreite) × #(masse.rohstaerke) mm gehobelt],
  [Auflagen], [vorn #(masse.auflage_vorn) mm, hinten #(masse.auflage_hinten) mm, #(masse.auflage_abstand) mm auseinander],
  [Kreuzung], [#(masse.kreuzung) mm über dem Boden, 2 × Gewindestange M8],
  [Ecken], [#(masse.domino_anzahl) × Domino #(masse.domino_dicke) × #(masse.domino_len) mm, je #(masse.domino_einbind) mm in beiden Teilen],
  [Untere Streben], [Rahmen A UK #rahmen_a.riegel_uk mm, Rahmen B UK #rahmen_b.riegel_uk mm über dem Fuß (Rahmen A im Ständer #(masse.riegel_a_licht) mm über dem Boden)],
  [Oberfläche], [geschliffen 180/240, 1× Holzöl (matt)],
  [Kanten], [Nach dem Verleimen #(masse.kanten_r_text) gerundet; #(masse.kreuzung_scharf) mm um die Kreuzung und die Gehrungsflächen der Füße scharf, dort abkleben],
)

#v(0.6em)
#hinweis[
  *Materialkosten voraussichtlich #kosten_summe.*
  Die Einzelposten ergeben #kosten_exakt. Die Summe ist auf die nächsten #kosten_rundung aufgerundet. Darin sind #kosten_belegt belegte Preise für Holz und Beschläge (Stand #preisstand) und eine Pauschale für Werkstattverbrauch enthalten. Die Arbeitszeit wird ausgewiesen, aber nicht in Geld umgerechnet.
]

= Rahmen A (hinten)

Rahmen A ist #rahmen_a.breite mm breit und #rahmen_a.hoehe mm hoch. Die Holme laufen vom Fuß bis unter die obere Traverse und sind #(masse.holm_a) mm lang; die untere Strebe sitzt #rahmen_a.riegel_uk mm über dem Fuß und damit im aufgestellten Ständer #(masse.riegel_a_licht) mm über dem Boden (Rahmen A steht unten vorn, die Füße haben darunter Platz); sie ist #(masse.riegel_a_len) mm lang und #(masse.breite) mm hoch. Die obere Traverse läuft über die volle Rahmenbreite.

= Rahmen B (vorn)

Rahmen B ist #rahmen_b.breite mm breit und #rahmen_b.hoehe mm hoch. Die Holme sind #(masse.holm_b) mm lang, die untere Strebe #(masse.riegel_b_len) mm. Sie sitzt #rahmen_b.riegel_uk mm über dem Fuß. Die beiden Klötze #(masse.klotz) × #(masse.klotz) mm sitzen hinter den Holmen unter der oberen Traverse; ihre Oberkante liegt bei #(masse.auflage_vorn) mm über dem Boden und bildet die vordere Auflage.

#v(0.8em)
#hinweis[
  *Gemeinsame Angaben.* Alle Teile sind #(masse.breite) × #(masse.staerke) mm, aus #(masse.rohbreite) × #(masse.rohstaerke) mm gehobelt. #(masse.domino_anzahl) Dominos #(masse.domino_dicke) × #(masse.domino_len) mm, je #(masse.domino_einbind) mm in beiden Teilen: an den oberen Ecken #(masse.domino_einbind) mm vom Traversenende, unten #(masse.domino_einbind) mm über der Riegelunterkante (Rahmen A also #(masse.riegel_a_domino) mm, Rahmen B #(masse.riegel_b_domino) mm über dem Fuß). Die unteren Holmenden werden auf Gehrung geschnitten (A #(masse.saege_a)°, B #(masse.saege_b)°); die Zeichnung zeigt die Fertigmaße bis zur kurzen Gehrungsseite. Oberfläche: geschliffen 180/240, einmal Holzöl (matt). Die Kanten werden nach dem Verleimen mit #(masse.kanten_r_text) gerundet, auch über die Stoßfugen; #(masse.kreuzung_scharf) mm um die Kreuzung und die Gehrungsflächen der Füße bleiben scharf (abkleben bzw. nur entgraten).
]

= Stückliste

Fertigmaße, ohne Gehrungszugabe. Die Holme werden am Fuß auf Gehrung geschnitten; die Rohlängen bis zur langen Gehrungskante sind #(masse.holm_a_roh) mm (A) und #(masse.holm_b_roh) mm (B).

#table(
  columns: (auto, 1fr, auto, auto, auto, 1.4fr),
  inset: (x: 5pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Rahmen*], [*Teil*], [*Länge*], [*Querschnitt*], [*Stück*], [*Hinweis*]),
  ..teile.map(t => (t.rahmen, t.teil, t.laenge, t.querschnitt, str(t.stueck), t.hinweis)).flatten(),
)

Zusammen zehn Holzteile je Ständer. Der Zuschnittplan für einen Ständer aus Neumaterial steht in der Bauanleitung; beim aktuellen Bau werden vorhandene Reste zuerst verwendet, der Einkauf steht in der Einkaufsliste. Rahmen A ist der hintere, schmalere (#(masse.rahmen_a_b) × #(masse.rahmen_a_h) mm), Rahmen B der vordere, breitere (#(masse.rahmen_b_b) × #(masse.rahmen_b_h) mm).

== Beschläge

#table(
  columns: (1fr, 1.4fr, auto, auto),
  inset: (x: 5pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Posten*], [*Produkt*], [*Menge*], [*Kosten*]),
  ..beschlaege.map(b => (b.posten, b.produkt, b.menge, b.kosten)).flatten(),
)

#block(breakable: false)[
  Dazu #(masse.domino_anzahl) Dominos #(masse.domino_dicke) × #(masse.domino_len) mm, eine Kette mit Haken sowie Leim, Hartöl und Schleifmittel; sie stecken in der Verbrauchspauschale. Die Gewindestange ist Meterware; für einen Ständer werden zwei Bolzen à #(masse.bolzen_len) mm abgelängt. Scheiben und Muttern kommen aus Gebinden; die Kosten sind anteilig aus den Gebinden gerechnet, inklusive Verschnitt.
]

= Materialkosten

#table(
  columns: (1fr, 1.6fr, auto),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Position*], [*Grundlage*], [*Betrag*]),
  ..kosten.map(k => (k.posten, k.detail, k.summe)).flatten(),
  [*Summe Material (aufgerundet)*], [], [*#kosten_summe*],
)

Die Einzelposten ergeben #kosten_exakt. Die Summe ist auf die nächsten #kosten_rundung aufgerundet. Belegt sind #kosten_belegt (Holz und Beschläge, Preisstand #preisstand, Bauhaus-Endpreise inkl. MwSt.). Die Preise sind eine Momentaufnahme; vor dem Kauf nachsehen. Die Beschlagkosten sind anteilig aus den Gebinden gerechnet; wer nur einen Ständer baut, kauft die Gebinde voll und liegt bei den Beschlägen höher, die Reste reichen für weitere Ständer. Die Materialkosten werden zum Einkaufspreis weitergegeben. Arbeitszeit, Werkzeug und Lieferung sind nicht enthalten.

== Arbeitszeit

#table(
  columns: (1fr, auto),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Posten*], [*Zeit*]),
  [Erstgespräch und Konstruktion, bisher erfasst], [#stunden_bisher h],
  [Fertigung in der Werkstatt, Erfahrungswert], [ca. #stunden_fertigung h],
  [Schätzung aus dem Modell: 8 Dominos, Schleifen, 1× Öl], [#modell_arbeit Arbeit + #modell_trocknung Trocknung],
)

Die Modellschätzung rechnet #modell_detail. Dazu kommen #modell_trocknung Trocknung. Zuschnitt, Fräsen und Leimen sind nicht enthalten. Die Arbeitszeit wird erfasst, aber nicht in Geld umgerechnet.

= Grundlagen

- Maße und Stückliste: aus dem Aufmaß und dem CAD-Modell des Ständers; die Zeichnungen kommen aus denselben Kennzahlen.
- Holzpreise: Bauhaus, Stand #preisstand.
- Beschlagpreise: Bauhaus, Stand #preisstand.
- Zeit: erfasste Projektzeit; Fertigung als Erfahrungswert, Modellschätzung für Dominos, Schleifen und Ölen.

Für die Werkstatt gilt die Bauanleitung; diese Zeichnungen dienen der Übersicht und der Maßkontrolle.

= Anhang

Die bemaßten Zeichnungen folgen auf den nächsten Seiten als eigene Blätter.

#page(width: 150mm, height: 238mm, margin: 0pt, header: none, footer: none, numbering: none)[
  #image("seite.svg", width: 150mm, height: 238mm)
]

#page(width: 150mm, height: 238mm, margin: 0pt, header: none, footer: none, numbering: none)[
  #image("rahmen-a.svg", width: 150mm, height: 238mm)
]

#page(width: 150mm, height: 238mm, margin: 0pt, header: none, footer: none, numbering: none)[
  #image("rahmen-b.svg", width: 150mm, height: 238mm)
]
