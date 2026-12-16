#set document(title: "Hackbrettständer – Zeichnung, Stückliste und Materialkosten")
#import "vorlagen/briefkopf.typ": geschaeftsbogen
#show: geschaeftsbogen.with(titel: "Hackbrettständer – Zeichnung, Stückliste und Materialkosten")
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
  #text(size: 22pt, weight: "bold")[Hackbrettständer]
  #v(0.2em)
  #text(size: 13pt)[Zeichnung, Stückliste und Materialkosten]
]

#v(0.4em)
#line(length: 100%, stroke: 0.8pt)
#v(0.8em)

Für ein Hackbrett: ein faltbarer X-Bock aus zwei geschlossenen Rechteckrahmen aus Buchenleimholz. Rahmen A steht hinten, ist schmaler und höher; Rahmen B steht vorn, ist breiter und trägt die vordere Auflage auf zwei Klötzen. An den Kreuzungspunkten halten zwei M8-Bolzen die Rahmen zusammen; zum Transport liegt A in der Öffnung von B.

Die nächsten beiden Seiten zeigen jeden Rahmen in seiner Ebene (true shape) mit den Fertigmaßen im Maßstab 1:6. Danach folgen die Stückliste, die Beschläge, die Materialkosten und die erfasste Arbeitszeit.

#grid(
  columns: (1fr, 1fr),
  gutter: 10pt,
  figure(
    image("iso.png", width: 100%),
    caption: [Aufgebaut: Rahmen B vorn, Rahmen A hinten, dazwischen die zwei Bolzen.],
  ),
  figure(
    image("seite.png", width: 100%),
    caption: [Seitenansicht: die Rahmen kreuzen sich bei 353 mm; die Auflagen liegen 710 und 800 mm hoch.],
  ),
)

#table(
  columns: (auto, 1fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Größe*], [*Wert*]),
  [Stellmaß (B × T × H)], [484 × 369 × 803 mm],
  [Rahmen A / B], [#rahmen_a.breite × #rahmen_a.hoehe mm / #rahmen_b.breite × #rahmen_b.hoehe mm],
  [Querschnitt], [40 × 18 mm, aus 43 × 19 mm gehobelt],
  [Auflagen], [vorn 710 mm, hinten 800 mm, 320 mm auseinander],
  [Kreuzung], [353 mm über dem Boden, 2 × Gewindestange M8],
  [Ecken], [8 × Domino 6 × 40 mm, je 20 mm in beiden Teilen],
  [Untere Streben], [Rahmen A UK #rahmen_a.riegel_uk mm, Rahmen B UK #rahmen_b.riegel_uk mm über dem Fuß (Rahmen A im Ständer 120 mm über dem Boden)],
  [Oberfläche], [geschliffen 120/180/240, 1× Holzöl (matt)],
  [Kanten], [Nach dem Verleimen R3 gerundet; 60 mm um die Kreuzung und die Gehrungsflächen der Füße scharf, dort abkleben],
)

#v(0.6em)
#hinweis[
  *Materialkosten voraussichtlich #kosten_summe.*
  Die Einzelposten ergeben #kosten_exakt. Die Summe ist auf die nächsten #kosten_rundung aufgerundet. Darin sind #kosten_belegt belegte Preise für Holz und Beschläge (Stand #preisstand) und eine Pauschale für Werkstattverbrauch enthalten. Die Arbeitszeit wird ausgewiesen, aber nicht in Geld umgerechnet.
]

#pagebreak()

= Rahmen A (hinten)

#figure(
  image("rahmen-a.svg"),
  caption: [Rahmen A in seiner Ebene, Maßstab 1:6. Gestrichelt die vier Domino-Taschen; oben sitzen sie in Holm und Traverse, unten in Holm und Riegel. Rot markiert: die 60 mm um die Kreuzung an der Holm-Innenkante, die nach dem Verleimen scharf bleiben und vor dem Fräsen abgeklebt werden.],
)

Rahmen A ist #rahmen_a.breite mm breit und #rahmen_a.hoehe mm hoch. Die Holme laufen vom Fuß bis unter die obere Traverse und sind #(rahmen_a.hoehe - 40) mm lang; die untere Strebe sitzt #rahmen_a.riegel_uk mm über dem Fuß und damit im aufgestellten Ständer 120 mm über dem Boden (Rahmen A steht unten vorn, die Füße haben darunter Platz); sie ist #(rahmen_a.breite - 80) mm lang und 40 mm hoch. Die obere Traverse läuft über die volle Rahmenbreite.

#pagebreak()

= Rahmen B (vorn)

#figure(
  image("rahmen-b.svg"),
  caption: [Rahmen B in seiner Ebene, Maßstab 1:6. Die beiden Klötze 40 × 40 mm liegen hinter den Holmen unter der oberen Traverse; die Domino-Taschen sind gestrichelt. Rot markiert: die 60 mm um die Kreuzung an der Holm-Innenkante, die nach dem Verleimen scharf bleiben und abgeklebt werden.],
)

Rahmen B ist #rahmen_b.breite mm breit und #rahmen_b.hoehe mm hoch. Die Holme sind #(rahmen_b.hoehe - 40) mm lang, die untere Strebe #(rahmen_b.breite - 80) mm. Sie sitzt #rahmen_b.riegel_uk mm über dem Fuß. Die beiden Klötze 40 × 40 mm sitzen hinter den Holmen unter der oberen Traverse; ihre Oberkante liegt bei 710 mm über dem Boden und bildet die vordere Auflage.

#v(0.8em)
#hinweis[
  *Gemeinsame Angaben.* Alle Teile sind 40 × 18 mm, aus 43 × 19 mm gehobelt. Acht Dominos 6 × 40 mm, je 20 mm in beiden Teilen: an den oberen Ecken 20 mm vom Traversenende, unten 20 mm über der Riegelunterkante (Rahmen A also #(rahmen_a.riegel_uk + 20) mm, Rahmen B #(rahmen_b.riegel_uk + 20) mm über dem Fuß). Die unteren Holmenden werden auf Gehrung geschnitten (A 22°, B 24°); die Zeichnung zeigt die Fertigmaße bis zur kurzen Gehrungsseite. Oberfläche: geschliffen 120/180/240, einmal Holzöl (matt). Die Kanten werden nach dem Verleimen mit R3 gerundet, auch über die Stoßfugen; 60 mm um die Kreuzung und die Gehrungsflächen der Füße bleiben scharf (abkleben bzw. nur entgraten).
]

#pagebreak()

= Stückliste

Fertigmaße, ohne Gehrungszugabe. Die Holme werden am Fuß auf Gehrung geschnitten; die Rohlängen bis zur langen Gehrungskante sind 832 mm (A) und 791 mm (B).

#table(
  columns: (auto, 1fr, auto, auto, auto, 1.4fr),
  inset: (x: 5pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Rahmen*], [*Teil*], [*Länge*], [*Querschnitt*], [*Stück*], [*Hinweis*]),
  ..teile.map(t => (t.rahmen, t.teil, t.laenge, t.querschnitt, str(t.stueck), t.hinweis)).flatten(),
)

Zusammen zehn Holzteile aus zwei Stollen à 2,5 m; der Verschnitt ist in den zwei Stollen enthalten. Rahmen A ist der hintere, schmalere (400 × 865 mm), Rahmen B der vordere, breitere (484 × 823 mm).

== Beschläge

#table(
  columns: (1fr, 1.4fr, auto, auto),
  inset: (x: 5pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Posten*], [*Produkt*], [*Menge*], [*Kosten*]),
  ..beschlaege.map(b => (b.posten, b.produkt, b.menge, b.kosten)).flatten(),
)

Dazu acht Dominos 6 × 40 mm, eine Kette mit Haken sowie Leim, Hartöl und Schleifmittel; sie stecken in der Verbrauchspauschale. Die Gewindestange ist Meterware; für einen Ständer werden zwei Bolzen à 110 mm abgelängt. Scheiben und Muttern kommen aus Gebinden; die Kosten sind anteilig aus den Gebinden gerechnet, inklusive Verschnitt.

#pagebreak()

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
