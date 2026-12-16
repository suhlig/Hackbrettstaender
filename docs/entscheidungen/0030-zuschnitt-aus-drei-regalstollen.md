# Entscheidung 0030: Zuschnitt aus drei Regalstollen

- **Status:** Angenommen

## Kontext

Entscheidung 0011 ging von zwei Stollen à 2,5 m aus. Der tatsächliche Zuschnitt mit Putzen, Sägekerben und Gehrungszugaben braucht mehr Länge; in der Werkstatt reichten zwei Stollen nicht, sondern es kam ein dritter hinzu.

## Entscheidung

Der Zuschnitt kommt aus **drei Stollen à 2,5 m** aus, jeweils erst ein Ende putzen:

- Stollen 1: 832 (Holm A, 825 + 7 mm Gehrung) + 791 (Holm B, 783 + 8 mm Gehrung) + 484 (Traverse B) + 320 (Riegel A) + 40 (Klotz)
- Stollen 2: 832 (Holm A) + 791 (Holm B) + 404 (Riegel B)
- Stollen 3: 400 (Traverse A) + 40 (Klotz)

Vom letzten Stollen bleiben nach dem Zuschnitt rund 2 m übrig. Die Klötze entstehen aus demselben Stollenprofil. Drei Stollen à 5,60 € sind 16,80 € Holz; eingekauft werden rund 4,1 kg.

Die Stollenzahl und der Rest stehen als Kennzahlen in `tools/build_model.py` und gehen von dort über `docs/masse.typ` in die Dokumente und die Kundenunterlagen. Das BenchUp-Panel rechnet weiterhin zwei Stollen (11,20 €), weil es Putzen und Sägekerben nicht abbildet (Entscheidung 0020, Issue #41); für Kundendokument und Werkstatt gelten drei Stollen.

## Konsequenzen

Die Materialkosten steigen um 5,60 € auf 16,80 € Holz; mit den anteiligen Beschlägen (2,47 €) und der Verbrauchspauschale (12,00 €) sind es 31,27 €, aufgerundet 35 € (Entscheidung 0022). Die Einkaufsliste für den Markt führt drei Stollen (16,80 €); mit den vollen Gebindepreisen der Beschläge sind es 28,75 €, mit den Stoppmuttern 49,70 €. Vom dritten Stollen bleiben rund 2 m als Vorrat.

## Quelle

`README.md`: „Zuschnitt“; `docs/bauanleitung.typ`: „Holz“; `docs/kundenzeichnung.typ`: „Stückliste“.

## Referenzen

- [Entscheidung 0011](0011-zuschnitt-aus-zwei-regalstollen.md) — ursprüngliche Aufteilung auf zwei Stollen, durch diese Entscheidung abgelöst.
- BenchUp [#41: Per-board cut/workshop allowance for gehrung/trim in get_cut_list and the Cutting Plan](https://github.com/zerobuck3d/benchup/issues/41) — fehlende Rohmaß-, Putz- und Gehrungszugabe im Cutting Plan; deshalb reichten zwei Stollen in der Praxis nicht.
