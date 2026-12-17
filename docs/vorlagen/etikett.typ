// Ein Etikett im Papierformat des Thermoking (Zijiang ZJ-58).
//
// Gemeinsam genutzt von docs/etiketten.typ (eine Seite je Etikett) und
// docs/etiketten-legende.typ (Beispiel mit Erklärung). Der Block ist genau
// eine Seite groß; die Ränder liegen als Inset darin. 57,86 mm Breite und
// 4,94 mm Seitenrand sind die Werte des Druckertreibers, 64,21 mm seine
// Standardhöhe.
//
// Schriftgrößen: Der Thermoking druckt mit 203 dpi und kennt kein Grau, jeder
// Ton wird gerastert. Kleine Schriften unter 7 pt und helles Grau zerfallen
// dabei in Punkte (Probedruck 12.12.2026). Darum ist alles schwarz und die
// kleinste Schrift 7 pt.

#let etikett_breite = 57.86mm
#let etikett_hoehe = 64.21mm
#let seitlicher_rand = 4.94mm

#let etikett(e, nummer: none, gesamt: none) = block(
  width: etikett_breite,
  height: etikett_hoehe,
  inset: (x: seitlicher_rand, top: 4mm, bottom: 3mm),
  above: 0pt,
  below: 0pt,
  breakable: false,
  {
    set text(font: "IBM Plex Sans", size: 9pt, fill: black, lang: "de")
    set par(leading: 0.5em, spacing: 0.7em)

    grid(
      columns: (1fr, auto),
      align: (left + horizon, right + horizon),
      column-gutter: 3mm,
      [
        #text(size: 7pt)[Hackbrettständer]
        #if e.variante != "" [
          #linebreak()
          #text(size: 7pt)[#e.variante]
        ]
        #linebreak()
        #text(size: 9pt, weight: "bold")[#e.rahmen]
      ],
      box(
        width: 10mm,
        height: 10mm,
        stroke: 0.7pt + black,
        radius: 1pt,
        align(center + horizon, text(size: 15pt, weight: "bold")[#e.kuerzel]),
      ),
    )

    v(3mm)
    text(size: 16pt, weight: "bold")[#e.teil]
    v(0.5mm)
    text(size: 28pt, weight: "bold")[#e.laenge]
    v(0.5mm)
    text(size: 11pt)[#e.querschnitt]
    v(2.5mm)
    text(size: 8.5pt, weight: "medium")[#e.hinweis]

    place(bottom + left, text(size: 7.5pt)[
      BenchUp: #e.benchup#if nummer != none [ · #nummer/#gesamt]
    ])
  },
)
