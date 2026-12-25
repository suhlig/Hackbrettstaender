// Gemeinsame Kopf- und Fußzeile für Kunden- und Werkstattdokumente.
//
// Der Briefkopf selbst kommt aus dem versionierten brand kit
// (github.com/suhlig/brand, Version siehe BRAND_VERSION im Makefile). Der
// Build holt den gepinnten Tag nach .cache/brand; hier steht nur die
// Weiterleitung, damit die Dokumente einen stabilen Importpfad behalten.
//
// Verwendung in einem Dokument:
//
//   #import "vorlagen/briefkopf.typ": briefkopf
//   #set document(title: "…")
//   #show: briefkopf
//
// Danach folgen die eigenen `#set`-Regeln und der Inhalt.

#import "/.cache/brand/templates/briefkopf.typ": briefkopf as brand-briefkopf

#let briefkopf(body) = {
  set text(lang: "de")
  brand-briefkopf(body)
}
