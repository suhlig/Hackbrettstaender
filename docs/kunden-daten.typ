// Erzeugt von tools/make_kundenunterlagen.py – nicht von Hand ändern.

#let preisstand = "12.12.2026"

#let rahmen = (
  (
    key: "A",
    titel: "Rahmen A (hinten)",
    breite: 400,
    hoehe: 865,
    klotz: false,
    riegel_uk: 136,
  ),
  (
    key: "B",
    titel: "Rahmen B (vorn)",
    breite: 484,
    hoehe: 823,
    klotz: true,
    riegel_uk: 80,
  ),
)

#let teile = (
  (
    rahmen: "A",
    teil: "Traverse oben",
    laenge: "400 mm",
    querschnitt: "40 × 18 mm",
    stueck: 1,
    hinweis: "über die volle Rahmenbreite",
  ),
  (
    rahmen: "A",
    teil: "Holm",
    laenge: "825 mm",
    querschnitt: "40 × 18 mm",
    stueck: 2,
    hinweis: "links und rechts; Fußende auf Gehrung",
  ),
  (
    rahmen: "A",
    teil: "Riegel unten",
    laenge: "320 mm",
    querschnitt: "40 × 18 mm",
    stueck: 1,
    hinweis: "zwischen den Holmen, Unterkante 136 mm (im Ständer 120 mm über dem Boden)",
  ),
  (
    rahmen: "B",
    teil: "Traverse oben",
    laenge: "484 mm",
    querschnitt: "40 × 18 mm",
    stueck: 1,
    hinweis: "über die volle Rahmenbreite",
  ),
  (
    rahmen: "B",
    teil: "Holm",
    laenge: "783 mm",
    querschnitt: "40 × 18 mm",
    stueck: 2,
    hinweis: "links und rechts; Fußende auf Gehrung",
  ),
  (
    rahmen: "B",
    teil: "Riegel unten",
    laenge: "404 mm",
    querschnitt: "40 × 18 mm",
    stueck: 1,
    hinweis: "zwischen den Holmen, Unterkante 80 mm",
  ),
  (
    rahmen: "B",
    teil: "Klotz",
    laenge: "40 mm",
    querschnitt: "40 × 18 mm",
    stueck: 2,
    hinweis: "hinter den Holmen, unter der Traverse; 40 × 40 mm Auflage",
  ),
)

#let kosten = (
  (
    posten: "Holz",
    detail: "2 × Buchen-Regelstollen 2,5 m, 19 × 43 mm, auf 40 × 18 mm gehobelt (inkl. Verschnitt)",
    summe: "11,20 €",
    belegt: true,
  ),
  (
    posten: "Beschläge",
    detail: "Gewindestange M8, Kunststoff- und Unterlegscheiben, Stoppmuttern",
    summe: "2,47 €",
    belegt: true,
  ),
  (
    posten: "Werkstattverbrauch",
    detail: "Dominos 6 × 40, Kette mit Haken, Leim, Hartöl, Schleifmittel (Pauschale aus dem Werkstattbestand)",
    summe: "12,00 €",
    belegt: false,
  ),
)

#let kosten_summe = "30 €"
#let kosten_exakt = "25,67 €"
#let kosten_rundung = "5 €"
#let kosten_belegt = "13,67 €"

#let beschlaege = (
  (
    posten: "Bolzen",
    produkt: "Gewindestange VZ",
    menge: "2 × 110 mm",
    kosten: "0,46 €",
  ),
  (
    posten: "Gleitscheibe im Spalt",
    produkt: "Suki Unterlegscheibe",
    menge: "2 Stk.",
    kosten: "0,91 €",
  ),
  (
    posten: "Unterlegscheibe außen",
    produkt: "Profi Depot Unterlegscheibe",
    menge: "4 Stk.",
    kosten: "0,26 €",
  ),
  (
    posten: "Stoppmutter",
    produkt: "Marinetech Stoppmutter",
    menge: "4 Stk.",
    kosten: "0,84 €",
  ),
)

#let stunden_bisher = "10,5"
#let stunden_fertigung = "8"
#let modell_arbeit = "1,2 h"
#let modell_trocknung = "24 h"
#let modell_detail = "40 min Dominos, 28 min Schleifen, 3,5 min Öl"
#let modell_fertig = "10"
