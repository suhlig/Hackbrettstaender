#set document(title: "Hackbrettständer – Etiketten-Legende")
#import "vorlagen/briefkopf.typ": geschaeftsbogen
#import "vorlagen/etikett.typ": etikett, etikett_breite, etikett_hoehe
#import "etiketten-daten.typ": etiketten
#import "masse.typ": masse

#show: geschaeftsbogen.with(titel: "Hackbrettständer – Etiketten-Legende")
#set par(leading: 0.62em, spacing: 1.05em)
#show heading.where(level: 1): set text(size: 13.5pt)
#show heading.where(level: 1): set block(above: 1.3em, below: 0.55em)

#let beispiel_index = etiketten.position(e => e.teil == "Holm rechts" and e.kuerzel == "B")
#let beispiel = etiketten.at(beispiel_index)

#let marke(n, dx: 0mm, dy: 0mm) = place(
  top + left,
  dx: dx,
  dy: dy,
  circle(
    radius: 1.45mm,
    fill: black,
    align(center + horizon, text(size: 5.5pt, weight: "bold", fill: white)[#n]),
  ),
)

#align(center)[
  #text(size: 18pt, weight: "bold")[Werkstatt-Etiketten]
  #v(0.2em)
  #text(size: 11pt)[Legende zum Etikett für den Thermoking]
]

#v(0.6em)
#line(length: 100%, stroke: 0.8pt)
#v(0.8em)

Jedes Etikett ist 57,86 × 64,21 mm groß, also genau eine Seite des Thermoking. Das Beispiel unten ist 1:1, du kannst es direkt neben ein gedrucktes Etikett legen.

#v(0.6em)

#grid(
  columns: (auto, 1fr),
  column-gutter: 12mm,
  align: (left + top, left + top),
  box(width: etikett_breite, height: etikett_hoehe, {
    etikett(beispiel, nummer: beispiel_index + 1, gesamt: etiketten.len())
    marke(1, dx: etikett_breite - 3.6mm, dy: 3.4mm)
    marke(2, dx: 0.35mm, dy: 9.45mm)
    marke(3, dx: 0.35mm, dy: 21.85mm)
    marke(4, dx: 0.35mm, dy: 35.0mm)
    marke(5, dx: 0.35mm, dy: 46.8mm)
    marke(6, dx: 0.35mm, dy: 54.35mm)
    marke(7, dx: 0.35mm, dy: 59.0mm)
  }),
  [
    #set text(size: 9pt)
    #set par(leading: 0.5em, spacing: 0.55em)
    #grid(
      columns: (5mm, 1fr),
      row-gutter: 2.6mm,
      [*1*], [*Rahmenkästchen:* A ist der hintere, schmalere und höhere Rahmen, B der vordere, breitere. Danach sortierst du die Teile in zwei Stapel.],
      [*2*], [*Rahmenzeile:* derselbe Rahmen in Worten.],
      [*3*], [*Teil:* der Werkstattname des Bretts.],
      [*4*], [*Fertigmaß:* die Länge, auf die gesägt wird, gemessen an der kurzen Gehrungsseite.],
      [*5*], [*Querschnitt:* #(masse.breite) × #(masse.staerke) mm, fertig gehobelt.],
      [*6*], [*Hinweis:* Sägeblattwinkel für die Fußgehrung oder der Einbauort.],
      [*7*], [*Fußzeile:* der Name, den BenchUp im Outliner für dieses Teil zeigt, und die laufende Nummer.],
    )
  ],
)

#v(0.4em)
#text(size: 8.5pt, fill: luma(70))[Beispiel: Etikett #(beispiel_index + 1) von #etiketten.len(), „#beispiel.teil“ in #beispiel.rahmen.]

= So findest du den Namen in BenchUp

+ Öffne im Seitenbereich den Abschnitt *Outliner*.
+ Klappe die Gruppe *Rahmen B vorn (breit, tiefer)* oder *Rahmen A hinten (schmal, hoeher)* auf.
+ Klicke das Brett in der 3D-Ansicht oder seinen Eintrag im Outliner an; die Zeile wird markiert.
+ Der Abschnitt *Entity Info* (falls eingeklappt, im Seitenbereich öffnen) zeigt das gewählte Objekt und seinen Namen.
+ Mit *Search objects* (Ctrl/Cmd+F) suchst du im Outliner nach einem Namen oder einer `#ID`.

Die Fußzeile jedes Etiketts nennt genau diesen Namen. Damit findest du ein Teil auch dann im Modell, wenn du nur das Etikett in der Hand hast.

= Etikett und Name im Outliner

#table(
  columns: (1fr, 1fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Auf dem Etikett*], [*Im Outliner*]),
  ..etiketten.map(e => ([#e.rahmen.split(" · ").at(0) · #e.teil], [#e.benchup])).flatten(),
)

#v(0.4em)
#block(
  width: 100%,
  inset: (x: 8pt, y: 6pt),
  radius: 2pt,
  fill: luma(242),
  stroke: (left: 2.5pt + luma(150)),
)[
  *Drucken:* `make etiketten-drucken` schickt die Etiketten ohne Skalierung an den Thermoking. Im Druckdialog die Seitengröße „57,86 × 64,21 mm“ und „tatsächliche Größe“ (100 %) wählen. Dieses Legendenblatt ist für A4 gedacht.
]
