// Einkaufsliste für den Baumarkt – eine Seite zum Mitnehmen.
//
// Die Mengen und Artikelnummern stammen aus dem Modell (tools/build_model.py),
// docs/regalstollen-bauhaus.md und docs/beschlaege-bauhaus.md; Preis und
// Bestand sind der Online-Abruf, dessen Datum unten steht.
//
//   typst compile docs/einkaufsliste.typ docs/einkaufsliste.pdf

#import "vorlagen/briefkopf.typ": geschaeftsbogen
#import "masse.typ": masse

#set document(title: "Einkaufsliste Bauhaus Reutlingen")
#show: geschaeftsbogen.with(titel: "Einkaufsliste")

#set text(size: 10pt)
#set par(leading: 0.55em)
#show heading: set text(size: 11.5pt, weight: "bold")
#show heading: set block(above: 1.05em, below: 0.5em)

#let kasten = box(width: 9.5pt, height: 9.5pt, radius: 1pt, stroke: 0.7pt + luma(110))
#let hinweis(body) = block(above: 0.35em, below: 0.7em, text(size: 8.5pt, fill: luma(85), body))
#let nummer(body) = text(font: "IBM Plex Mono", size: 8.5pt, fill: luma(70), body)
#let menge(body) = text(size: 9pt, body)

#let liste(..zeilen) = table(
  columns: (auto, 1fr, auto, auto),
  inset: (x: 5pt, y: 4.5pt),
  align: (center, left, center, right),
  stroke: none,
  table.header([], [*Teil*], [*Menge*], [*Preis*]),
  table.hline(stroke: 0.7pt + luma(140)),
  ..zeilen,
)

// Der aktuelle Bau umfasst zwei Ständer der Variante 2. Für die
// Standardvariante bleibt die frühere Einzelständer-Liste erhalten.
#let aktueller_bau = masse.variante == "Variante 2"

#text(size: 17pt, weight: "bold")[Einkauf Bauhaus Reutlingen]
#v(-0.2em)
#text(size: 10pt, fill: luma(90))[
  #if aktueller_bau [2 × Hackbrettständer Variante 2 – Holzbedarf] else [Hackbrettständer – Holz, Beschläge, Eisenwaren]
]

= Holz

#if aktueller_bau [
  Für zwei Ständer der Variante 2: *4 neue Regalstollen* kaufen. Dazu kommt der vorhandene Rest von rund 2 m aus Variante 1. Vor dem Zuschnitt werden die neuen Stollen auf #(masse.breite) × #(masse.staerke) mm gehobelt.

  #liste(
    [ #kasten ],
    [
      *Regalstollen Buche*, #(masse.stock_lang) × #(masse.rohbreite) × #(masse.rohstaerke) mm
      #linebreak()
      #nummer[Art. 14089371] · 5,60 € je Stück
    ],
    [ 4 Stück ],
    [ 22,40 € ],
  )

  #hinweis[Zusammen mit dem 2-m-Rest sind es 12 m für 10,42 m Rohzuschnitt (20 Holzteile). Mit 20 mm Putz je Stollen (10 mm je Ende) und 5 mm Sägekerbe je Schnitt bleiben rund 1,38 m Reserve; der knappste Stollen hat noch etwa 18 cm Luft. Ein sechster neuer Stollen ist nicht nötig. 75 Stück im Markt. Gerade Stollen aussuchen: Ein krummer oder verdrehter wird aussortiert, nicht gerichtet.]
] else [
  #(masse.stollen_anzahl) Regalstollen Buche, alle #(masse.stock_lang) mm lang. Vor dem Zuschnitt werden sie auf #(masse.breite) × #(masse.staerke) mm gehobelt.

  #liste(
    [ #kasten ],
    [
      *Regalstollen Buche*, #(masse.stock_lang) × #(masse.rohbreite) × #(masse.rohstaerke) mm
      #linebreak()
      #nummer[Art. 14089371] · 5,60 € je Stück
    ],
    [ #(masse.stollen_anzahl) Stück ],
    [ 16,80 € ],
  )

  #hinweis[75 Stück im Markt. Gerade Stollen aussuchen: Ein krummer oder verdrehter wird aussortiert, nicht gerichtet.]
]

#if aktueller_bau [
  = Bereits eingekauft – nichts nachkaufen

  Für zwei Ständer sind die Beschläge, Eisenwaren und Muttern vorhanden:

  #list(
    [#kasten#h(5pt)*Gewindestange M8*, 1 m – reicht für 4 Bolzen à #(masse.bolzen_len) mm],
    [#kasten#h(5pt)Kunststoffscheiben #(masse.scheibe_kunststoff_d) mm: 4 Stück],
    [#kasten#h(5pt)Unterlegscheiben #(masse.scheibe_aussen_d) mm: 8 Stück],
    [#kasten#h(5pt)Stoppmuttern M8, DIN 985, A4: 8 Stück],
    [#kasten#h(5pt)Kette, #(masse.kette_glied)-mm-Glieder: 2 × etwa #(masse.kette_len) mm],
    [#kasten#h(5pt)Karabinerhaken oder offene Haken: 2],
    [#kasten#h(5pt)Ringschrauben oder Ösenschrauben Ø 4 × 40: 4],
  )

  #hinweis[Alles bereits eingekauft; nur auf Vollständigkeit prüfen. Die Kette begrenzt die Öffnung: ein Glied weiter verändert sie um gut 1°.]
] else [
  = Beschläge

  Die Kreuzung: zwei Bolzen aus einer Gewindestange, Kunststoffscheiben im Spalt, außen Scheiben und Muttern.

  #liste(
    [ #kasten ],
    [
      *Gewindestange VZ*, M 8, 1 m
      #linebreak()
      #nummer[Art. 24579829]
    ],
    [#menge[1 Stück]],
    [ 1,90 € ],
    [ #kasten ],
    [
      *Unterlegscheibe Suki*, Kunststoff, #(masse.scheibe_kunststoff_d) mm, 8 Stück
      #linebreak()
      #nummer[Art. 10776932]
    ],
    [#menge[1 Packung]],
    [ 3,65 € ],
    [ #kasten ],
    [
      *Unterlegscheibe Profi Depot*, #(masse.scheibe_aussen_d) mm, 100 Stück
      #linebreak()
      #nummer[Art. 10826693]
    ],
    [#menge[1 Packung]],
    [ 6,40 € ],
  )

  #hinweis[Gewindestange 20 Stück im Markt, Kunststoffscheiben 5, Unterlegscheiben 16. Aus 1 m Stange werden neun Bolzen, genug für vier Ständer; Scheiben und Muttern gibt es nur im Gebinde.]

  = Eisenwaren

  #liste(
    [ #kasten ],
    [*Kette*, #(masse.kette_glied)-mm-Glieder, etwa #(masse.kette_len) mm],
    [#menge[1]],
    [#menge[Kette nach Maß]],
    [ #kasten ],
    [*Karabinerhaken* oder offener Haken],
    [#menge[1]],
    [],
    [ #kasten ],
    [*Ringschraube* oder Ösenschraube, Ø 4 × 40],
    [#menge[2]],
    [],
  )

  #hinweis[Für diese drei Teile gibt es im Projekt keine Artikelnummer; im Markt aussuchen. Die Kette begrenzt die Öffnung: ein Glied weiter verändert sie um gut 1°.]

  = Nicht vorrätig – bestellen

  #liste(
    [ #kasten ],
    [
      *Stoppmutter M 8*, DIN 985, Edelstahl A4, 100 Stück
      #linebreak()
      #nummer[Art. 30585133]
    ],
    [#menge[1 Packung]],
    [ 20,95 € ],
  )

  #hinweis[In Reutlingen nicht vorrätig; online oder über das Fachcentrum bestellen. Vier Stück braucht der Ständer. Wer nicht warten will, nimmt eine Packung M 8-Stoppmuttern aus dem Schraubensortiment – das Modell sieht Edelstahl A4 vor.]
]

= Aus dem Werkstattbestand prüfen

Nur kaufen, was fehlt:

#list(
  [#kasten#h(5pt)D3-Leim],
  [#kasten#h(5pt)Holzöl],
  [#kasten#h(5pt)Schleifpapier 180, 240],
  [#kasten#h(5pt)Holzbohrer #(masse.loch_dm) mm, mindestens #(masse.bolzen_len) mm lang],
  [#kasten#h(5pt)Dominos #(masse.domino_dicke) × #(masse.domino_len), #(if aktueller_bau [16 Stück – 2 × #(masse.domino_anzahl)] else [#(masse.domino_anzahl) Stück – laut Bauanleitung vorhanden])],
)

#v(0.6em)
#line(length: 100%, stroke: 0.7pt + luma(140))
#v(0.4em)

#if aktueller_bau [
  #text(size: 11.5pt)[*Zu kaufen: 22,40 €*] – 4 Regalstollen. Beschläge, Kette und Muttern sind bereits eingekauft; alles andere kommt aus dem Werkstattbestand.
] else [
  #text(size: 11.5pt)[*Holz und Beschläge zusammen 28,75 €*] – mit den Stoppmuttern 49,70 €, Kette, Haken und Ösen zum Marktpreis dazu. Alles andere kommt aus dem Werkstattbestand.
]

#v(0.3em)
#text(size: 8.5pt, fill: luma(85))[Preise inkl. MwSt. und Marktbestand: Online-Abruf bei bauhaus.info vom 12.12.2026. Der Bestand ändert sich täglich – vor der Fahrt noch einmal nachsehen.]
