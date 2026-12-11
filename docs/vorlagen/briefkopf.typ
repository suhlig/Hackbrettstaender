// Gemeinsame Kopf- und Fußzeile für Kunden- und Werkstattdokumente.
//
// Verwendung in einem Dokument:
//
//   #import "vorlagen/briefkopf.typ": geschaeftsbogen
//   #set document(title: "…")
//   #show: geschaeftsbogen.with(titel: "…")
//
// Danach folgen die eigenen `#set`-Regeln und der Inhalt. Der Titel steht
// rechts in der Kopfzeile; die Kontaktdaten stehen in der Fußzeile.

#let name = [Steffen Uhlig – Hobbytischler]
#let werkstatt = [Werkstatt: Hindenburgstr. 20, 71149 Bondorf]
#let telefon = [Telefon: +49 151 2535 0419]
#let email = [eMail: s\@uhlig.it]

#let geschaeftsbogen(titel: "", lang: "de", body) = {
  set page(
    paper: "a4",
    margin: (x: 20mm, top: 20mm, bottom: 22mm),
    numbering: "1",
    header: context {
      let page-number = counter(page).get().first()
      set text(font: "IBM Plex Sans", size: 8pt, fill: luma(90))
      grid(
        columns: (1fr, auto),
        align: (left + horizon, right + horizon),
        text(size: 12pt, weight: "bold", fill: luma(30))[#name],
        [
          #text(size: 8pt)[#titel]
          #linebreak()
          #text(size: 8pt)[Seite #page-number]
        ],
      )
      v(2pt)
      line(length: 100%, stroke: 0.5pt + luma(180))
    },
    footer: context {
      set text(font: "IBM Plex Mono", size: 7.5pt, fill: luma(80))
      v(3pt)
      line(length: 100%, stroke: 0.5pt + luma(180))
      v(3pt)
      grid(
        columns: (1fr, auto, auto),
        column-gutter: 10pt,
        align: (left, center, right),
        [#werkstatt],
        [#telefon],
        [#email],
      )
    },
  )
  set text(font: "IBM Plex Sans", size: 10.5pt, lang: lang)
  show raw: set text(font: "IBM Plex Mono")
  body
}
