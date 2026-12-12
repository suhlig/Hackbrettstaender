// Werkstatt-Etiketten, eine Seite je Bauteil.
//
// Der Thermoking ist ein Zijiang ZJ-58 mit 58-mm-Rolle. Sein Treiber kennt nur
// 57,86 mm Breite; die Standardseite ist 57,86 × 64,21 mm. Genau diese Maße
// stehen in vorlagen/etikett.typ, damit beim Drucken nichts skaliert wird.
// Links und rechts bleiben je 4,94 mm unbedruckbar, also 48 mm nutzbare Breite.
// Für eine andere Rolle nur die beiden Werte dort ändern und dieselbe Größe im
// Druckdialog wählen.
#import "vorlagen/etikett.typ": etikett, etikett_breite, etikett_hoehe
#import "etiketten-daten.typ": etiketten

#set page(
  width: etikett_breite,
  height: etikett_hoehe,
  margin: 0mm,
  fill: white,
)

#for (i, e) in etiketten.enumerate() {
  if i > 0 { pagebreak() }
  etikett(e, nummer: i + 1, gesamt: etiketten.len())
}
