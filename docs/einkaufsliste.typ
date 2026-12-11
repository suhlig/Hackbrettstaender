// Einkaufsliste für den Baumarkt – eine Seite zum Mitnehmen.
//
// Die Mengen und Artikelnummern stammen aus dem Modell (tools/build_model.py),
// docs/regalstollen-bauhaus.md und docs/beschlaege-bauhaus.md; Preis und
// Bestand sind der Online-Abruf, dessen Datum unten steht.
//
//   typst compile docs/einkaufsliste.typ docs/einkaufsliste.pdf

#import "vorlagen/briefkopf.typ": geschaeftsbogen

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

#text(size: 17pt, weight: "bold")[Einkauf Bauhaus Reutlingen]
#v(-0.2em)
#text(size: 10pt, fill: luma(90))[Hackbrettständer – Holz, Beschläge, Eisenwaren]

= Holz

Drei Regalstollen Buche, alle 2,5 m lang. Vor dem Zuschnitt werden sie auf 40 × 18 mm gehobelt.

#liste(
  [ #kasten ],
  [
    *Regalstollen Buche*, 2500 × 43 × 19 mm
    #linebreak()
    #nummer[Art. 14089371] · 5,60 € je Stück
  ],
  [ 3 Stück ],
  [ 16,80 € ],
)

#hinweis[75 Stück im Markt. Gerade Stollen aussuchen: Ein krummer oder verdrehter wird aussortiert, nicht gerichtet.]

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
    *Unterlegscheibe Suki*, Kunststoff, 17 mm, 8 Stück
    #linebreak()
    #nummer[Art. 10776932]
  ],
  [#menge[1 Packung]],
  [ 3,65 € ],
  [ #kasten ],
  [
    *Unterlegscheibe Profi Depot*, 25 mm, 100 Stück
    #linebreak()
    #nummer[Art. 10826693]
  ],
  [#menge[1 Packung]],
  [ 6,40 € ],
)

#hinweis[Gewindestange 20 Stück im Markt, Kunststoffscheiben 5, Unterlegscheiben 16. Aus 1 m Stange werden acht Bolzen, also vier Ständer; Scheiben und Muttern gibt es nur im Gebinde.]

= Eisenwaren

#liste(
  [ #kasten ],
  [*Kette*, 3-mm-Glieder, etwa 600 mm],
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

= Aus dem Werkstattbestand prüfen

Nur kaufen, was fehlt:

#list(
  [#kasten#h(5pt)D3-Leim],
  [#kasten#h(5pt)Holzöl],
  [#kasten#h(5pt)Schleifpapier 120, 180, 240],
  [#kasten#h(5pt)Holzbohrer 8,5 mm, mindestens 110 mm lang],
  [#kasten#h(5pt)Dominos 6 × 40, 8 Stück – laut Bauanleitung vorhanden],
)

#v(0.6em)
#line(length: 100%, stroke: 0.7pt + luma(140))
#v(0.4em)

#text(size: 11.5pt)[*Holz und Beschläge zusammen 28,75 €*] – mit den Stoppmuttern 49,70 €, Kette, Haken und Ösen zum Marktpreis dazu. Alles andere kommt aus dem Werkstattbestand.

#v(0.3em)
#text(size: 8.5pt, fill: luma(85))[Preise inkl. MwSt. und Marktbestand: Online-Abruf bei bauhaus.info vom 12.12.2026. Der Bestand ändert sich täglich – vor der Fahrt noch einmal nachsehen.]
