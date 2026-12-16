#set document(title: "Hackbrettständer – Bauanleitung")
#import "vorlagen/briefkopf.typ": geschaeftsbogen
#import "masse.typ": masse
#show: geschaeftsbogen.with(titel: "Hackbrettständer – Bauanleitung")
#set par(leading: 0.62em, spacing: 1.05em)
#set heading(numbering: "1.")

#show heading.where(level: 1): set text(size: 13.5pt)
#show heading.where(level: 1): set block(above: 1.3em, below: 0.8em)
#show heading.where(level: 2): set text(size: 11pt, weight: "bold")
#show heading.where(level: 2): set block(above: 1em, below: 0.6em)

#let hinweis(body) = block(
  width: 100%,
  inset: (x: 8pt, y: 6pt),
  radius: 2pt,
  fill: luma(242),
  stroke: (left: 2.5pt + luma(150)),
  body,
)

#let kaestchen() = box(square(size: 7.5pt, stroke: 0.6pt))

#let pruefung(body) = block(above: 0.4em, below: 0.4em, grid(
  columns: (18pt, 1fr),
  align(center + horizon, kaestchen()),
  body,
))

#align(center)[
  #text(size: 22pt, weight: "bold")[Hackbrettständer]
  #v(0.2em)
  #text(size: 13pt)[Bauanleitung]
]

#v(0.4em)
#line(length: 100%, stroke: 0.8pt)
#v(0.8em)

Ein faltbarer X-Bock für ein Hackbrett: zwei geschlossene Rahmen aus gehobeltem Buchenleimholz #(masse.breite) × #(masse.staerke) mm, #(masse.domino_anzahl) Dominos, zwei Bolzen, zwei Auflageklötze. Etwa ein Tag in der Werkstatt, rund 20 € Material.

#figure(
  image("iso.png", width: 62%),
  caption: [Rahmen A (#(masse.rahmen_a_b) × #(masse.rahmen_a_h) mm) steht hinten, Rahmen B (#(masse.rahmen_b_b) × #(masse.rahmen_b_h) mm) liegt vorn und klappt zum Transport in B hinein.],
)

#table(
  columns: (auto, 1fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Größe*], [*Wert*]),
  [Stellmaß], [#(masse.stellmass_b) × #(masse.stellmass_t) × #(masse.stellmass_h) mm],
  [Rahmen A / B], [#(masse.rahmen_a_b) × #(masse.rahmen_a_h) mm / #(masse.rahmen_b_b) × #(masse.rahmen_b_h) mm],
  [Querschnitt], [#(masse.breite) × #(masse.staerke) mm, aus #(masse.rohbreite) × #(masse.rohstaerke) gehobelt],
  [Kreuzung], [#(masse.kreuzung) mm über dem Boden, 2 × Gewindestange M8],
  [Auflagen], [vorn #(masse.auflage_vorn), hinten #(masse.auflage_hinten) mm, #(masse.auflage_abstand) mm auseinander, Brett etwa #(masse.brett_neigung)° geneigt],
  [Kanten], [Nach dem Verleimen #(masse.kanten_r_text) gerundet; #(masse.kreuzung_scharf) mm um die Kreuzung und die Gehrungsflächen der Füße scharf (abkleben)],
)

#block(above: 0.9em, below: 0.3em, text(size: 13.5pt, weight: "bold")[Inhalt])
#show outline.entry: set text(size: 9.5pt)
#outline(title: none, depth: 1)

= Bevor du anfängst

== Holz

Zwei Regalstollen Buche, #(masse.stock_lang) × #(masse.rohbreite) × #(masse.rohstaerke) mm, zusammen 11,20 €. Vor dem Zuschnitt werden sie auf #(masse.breite) × #(masse.staerke) mm gehobelt. Nach dem Zuschnitt blieben im gebauten Ständer rund 30 cm übrig. Preise, Gewichte und Bestand der Märkte stehen in `docs/regalstollen-bauhaus.md`.

Alle Maße und Fräsungen rechnen mit dem *gehobelten* Querschnitt von #(masse.breite) × #(masse.staerke) mm. Ein krummer oder verdrehter Stollen wird aussortiert, nicht gerichtet.

== Beschläge und Kleinteile

#table(
  columns: (1fr, auto, auto),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Teil*], [*Menge*], [*Wo*]),
  [Domino #(masse.domino_dicke) × #(masse.domino_len) mm], [#(masse.domino_anzahl)], [vorhanden],
  [Gewindestange M8, 1 m], [1], [Bauhaus, Art. 24579829],
  [Kunststoffscheibe #(masse.scheibe_kunststoff_d) × #(masse.scheibe_bohrung) mm], [1 Packung (8 Stk.)], [Art. 10776932],
  [Unterlegscheibe #(masse.scheibe_aussen_d) × #(masse.scheibe_bohrung) mm], [1 Packung (100 Stk.)], [Art. 10826693],
  [Stoppmutter M8, DIN 985, A4], [1 Packung (100 Stk.)], [Art. 30585133],
  [Kette, #(masse.kette_glied)-mm-Glieder, etwa #(masse.kette_len) mm], [1], [Eisenwaren],
  [Karabinerhaken oder offener Haken], [1], [Eisenwaren],
  [Ringschraube oder Ösenschraube Ø 4 × 40], [2], [Eisenwaren],
)

Produktlinks, Preise und Bestand der Beschläge: `docs/beschlaege-bauhaus.md`. Je Ständer sind das rund 2,50 € Beschläge.

== Werkzeug

- Dominofräse DF 500, Fräser #(masse.domino_dicke) mm, Queranschlag
- Kreissäge mit Winkelanschlag, Blatt um #(masse.saege_b)° und #(masse.saege_a)° schwenkbar
- Oberfräse mit Rundungsfräser *#(masse.kanten_r_text)*
- Bohrmaschine, #(masse.loch_dm)-mm-Holzbohrer, mindestens #(masse.bolzen_len) mm lang (oder von beiden Seiten bohren)
- Vier lange Schraubzwingen, Anschlagwinkel, Maßband, Streichmaß, Bleistift
- Feile (halbrund oder fein), Schleifpapier 120/180/240, Öl oder Wachs
- 13er Schlüssel oder Ratsche für M8

= Zuschnitt

#table(
  columns: (1fr, auto, auto, auto),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Teil*], [*Länge*], [*Querschnitt*], [*Stück*]),
  [Traverse A, oben], [#(masse.rahmen_a_b) mm], [#(masse.breite) × #(masse.staerke) mm], [1],
  [Riegel A, unten zwischen den Holmen], [#(masse.riegel_a_len) mm], [#(masse.breite) × #(masse.staerke) mm], [1],
  [Holm A, links und rechts], [#(masse.holm_a) mm], [#(masse.breite) × #(masse.staerke) mm], [2],
  [Traverse B, oben], [#(masse.rahmen_b_b) mm], [#(masse.breite) × #(masse.staerke) mm], [1],
  [Riegel B, unten zwischen den Holmen], [#(masse.riegel_b_len) mm], [#(masse.breite) × #(masse.staerke) mm], [1],
  [Holm B, links und rechts], [#(masse.holm_b) mm], [#(masse.breite) × #(masse.staerke) mm], [2],
  [Klötze, aus demselben Stollen], [#(masse.klotz) × #(masse.klotz) mm], [#(masse.breite) × #(masse.staerke) mm], [2],
)

Die Holme reichen vom Boden bis zur oberen Traverse und sind um deren Breite kürzer als die Rahmenhöhe: #(masse.rahmen_a_h) − #(masse.breite) = #(masse.holm_a) und #(masse.rahmen_b_h) − #(masse.breite) = #(masse.holm_b) mm. Die unteren Streben sitzen zwischen ihnen: #(masse.rahmen_a_b) − 2 × #(masse.breite) = #(masse.riegel_a_len) und #(masse.rahmen_b_b) − 2 × #(masse.breite) = #(masse.riegel_b_len) mm. Die Strebe von Rahmen B sitzt #(masse.riegel_b_uk) mm über dem Fuß. Die Strebe von Rahmen A sitzt #(masse.riegel_a_uk) mm über dem Fuß; Rahmen A steht unten vorn, deshalb liegt seine Strebe im aufgestellten Ständer #(masse.riegel_a_licht) mm über dem Boden und die Füße haben darunter Platz.

Aufteilung auf zwei Stollen, jeweils erst ein Ende putzen:

- Stollen 1: #(masse.holm_a_roh) (Holm A, #(masse.holm_a) + #(masse.gehrung_zugabe_a) mm Gehrung) + #(masse.holm_b_roh) (Holm B, #(masse.holm_b) + #(masse.gehrung_zugabe_b) mm Gehrung) + #(masse.rahmen_b_b) (Traverse B) + #(masse.riegel_a_len) (Riegel A) + #(masse.klotz) (Klotz)
- Stollen 2: #(masse.holm_a_roh) (Holm A) + #(masse.holm_b_roh) (Holm B) + #(masse.riegel_b_len) (Riegel B) + #(masse.rahmen_a_b) (Traverse A) + #(masse.klotz) (Klotz)

Die Schnittenden müssen winklig sein, weil die Teile satt aufeinander stoßen. Teile beschriften: A oder B, und an den Holmen das Fußende und die Neigung markieren (A hinten #(masse.saege_a)°, B vorn #(masse.saege_b)°). Die Gehrung wird direkt auf das Fertigmaß geschnitten (Abschnitt 5); bis zur langen Gehrungskante braucht ein Holmende deshalb #(masse.gehrung_zugabe_b) bzw. #(masse.gehrung_zugabe_a) mm mehr, das sind die #(masse.holm_b_roh) und #(masse.holm_a_roh) in der Aufteilung. Die Längen in der Tabelle sind die fertigen Maße.

Die nächsten beiden Seiten zeigen jeden Rahmen in seiner Ebene (true shape) im Maßstab 1:5, so wie er flach auf der Werkbank liegt. Die gestrichelten Rechtecke sind die Domino-Taschen; die Maße sind die Fertigmaße, gemessen an der kurzen Gehrungsseite.

#pagebreak()
#figure(
  image("rahmen-a.svg"),
  caption: [Rahmen A (hinten) in seiner Ebene, Maßstab 1:5, nach DIN 919-1 bemaßt. Gestrichelt die vier Domino-Taschen; oben sitzen sie in Holm und Traverse, unten in Holm und Riegel. Die #(masse.kreuzung_scharf) mm um die Kreuzung an der Holm-Innenkante sind bemaßt und bleiben nach dem Verleimen scharf (vor dem Fräsen abkleben). Gezeigt ist der flache Rahmen vor dem Gehrungsschnitt.],
)

#pagebreak()
#figure(
  image("rahmen-b.svg"),
  caption: [Rahmen B (vorn) in seiner Ebene, Maßstab 1:5, nach DIN 919-1 bemaßt. Die beiden Klötze #(masse.klotz) × #(masse.klotz) mm liegen hinter den Holmen unter der oberen Traverse. Die untere Strebe sitzt hier #(masse.riegel_b_uk) mm über dem Fuß. Die #(masse.kreuzung_scharf) mm um die Kreuzung an der Holm-Innenkante sind bemaßt und bleiben nach dem Verleimen scharf (abkleben).],
)

= Ecken: Dominos

Jede der #(masse.domino_anzahl) Ecken ist ein stumpfer Stoß mit einem Domino #(masse.domino_dicke) × #(masse.domino_len) mm, je #(masse.domino_einbind) mm in beiden Teilen. Der Domino steht in der Rahmenebene, also längs in den Holmen und quer in den Riegeln.

- In der *#(masse.staerke)-mm-Dicke* liegt er mittig: #(masse.halb_staerke) mm von jeder Fläche, #(masse.domino_dicke) mm Fleisch je Seite.
- In der *#(masse.breite)-mm-Richtung* liegt er mittig: Mittellinie #(masse.domino_breite) mm von jeder Kante, der #(masse.domino_breite) mm breite Schlitz beginnt #(masse.domino_breite_halb) mm von der Kante.
- An den *oberen* Ecken stößt der Holm mit der Stirnfläche gegen die Traverse: Schlitzmitte #(masse.domino_einbind) mm vom Traversenende.
- An den *unteren* Ecken stößt der Riegel mit der Stirnfläche gegen die Innenfläche des Holms: Schlitzmitte #(masse.domino_einbind) mm über der Riegelunterkante, also hinten #(masse.riegel_a_domino) mm, vorn #(masse.riegel_b_domino) mm über dem Fuß.

+ Die Mittellinien anreißen: an der Holmstirnfläche #(masse.domino_einbind) mm von beiden Kanten, an der Traverse #(masse.domino_einbind) mm vom Ende, am Riegel #(masse.domino_einbind) mm von seiner Unterkante, am Holm hinten #(masse.riegel_a_domino) mm, vorn #(masse.riegel_b_domino) mm über dem Fußende.
+ DF 500 mit #(masse.domino_dicke)-mm-Fräser, Tiefe #(masse.domino_tiefe) mm, Anschlag auf #(masse.halb_staerke) mm, Queranschlag auf die angerissene Linie.
+ Je Ecke einen der beiden Schlitze auf „breit“ fräsen, damit die Ecke ohne Zwang zusammenrutscht.
+ Alle acht Ecken trocken stecken und prüfen: Die Rahmen müssen sich ohne Nachdruck schließen, die Kanten bündig stehen.

= Probelauf

Jeden Rahmen trocken stecken, mit zwei Zwingen zusammenhalten und die Diagonalen messen, denn ein Stoß mit Domino richtet sich nicht von selbst aus: Rahmen A #(masse.diagonal_a) mm, Rahmen B #(masse.diagonal_b) mm. Weicht eine Diagonale ab, sitzt ein Domino nicht mittig – lieber jetzt nacharbeiten als nach dem Leimen.

Der Rahmen steht dabei auf den Holmenden; erst nach dem Anschrägen (nächster Abschnitt) liegt er flächig auf.

= Füße

Die Füße sind die unteren Enden der vier Holme. Eine Strebe am Boden gibt es nicht – die untere Strebe von Rahmen A sitzt im aufgestellten Ständer #(masse.riegel_a_licht) mm über dem Boden, weil Rahmen A unten vorn steht und die Füße darunter Platz haben; die Strebe von Rahmen B sitzt #(masse.riegel_b_uk) mm über dem Fuß. Deshalb steht der Ständer auf vier Punkten wie ein Stuhl und nicht auf einer langen Kante, die auf keinem realen Boden satt aufliegt.

Weil die Rahmen geneigt stehen, liegt ein rechtwinklig abgesägtes Holmende sonst nur auf einer Kante auf. Jedes untere Holmende wird deshalb mit geneigtem Sägeblatt quer zur #(masse.staerke)-mm-Dicke angeschnitten – hinten (Rahmen A) #(masse.saege_a)°, vorn (Rahmen B) #(masse.saege_b)°:

- Sägeblatt auf #(masse.saege_b)° (Holm B) bzw. #(masse.saege_a)° (Holm A) stellen; die Rahmenneigung ist #(masse.neigung_b)° bzw. #(masse.neigung_a)°, über die #(masse.breite) mm Auflage macht die Rundung weniger als #(masse.saege_fehler) mm aus.
- Den Holm flach auf die #(masse.breite)-mm-Fläche legen und das Ende so kürzen, dass die kurze Seite #(masse.holm_b) mm (Holm B) bzw. #(masse.holm_a) mm (Holm A) misst.
- Welche Seite tief liegt, zeigt der Probelauf: In der geneigten Lage berührt nur eine Kante den Boden; der Schnitt nimmt sie weg.
- Nach dem Schnitt liegt die Gehrungsfläche im aufgestellten Ständer waagerecht auf.

#figure(
  image("fussgehrung.png", width: 80%),
  caption: [Holmende isometrisch. Das Sägeblatt steht auf #(masse.saege_b)° (vorn) bzw. #(masse.saege_a)° (hinten); die Rahmenneigung rechnet sich zu #(masse.neigung_b)° bzw. #(masse.neigung_a)°, die Rundung liegt unter #(masse.saege_fehler) mm. Gestrichelt die ursprüngliche Stirnfläche, an der der Winkel gemessen wird. Die Länge folgt aus dem Zuschnitt.],
)

Kontrolle: Beide Rahmen aufstellen; jeder muss satt und ohne Kippeln auf der Bank stehen. Ein Lineal unter der Strebe muss Luft haben.

#hinweis[
  Warum die Strebe hochsitzt: Auf einer langen Kante liegt kein Boden satt, irgendwo hebt immer eine Unebenheit den ganzen Rahmen an. Mit vier kurzen Füßen an den Ecken steht der Ständer wie ein Stuhl; ein Restkippeln gleichen vier Filzgleiter aus. Außerdem liegt die Strebe nicht im Wasser und nicht im Schmutz.
]

= Verleimen

Die Teile werden erst nach dem Verleimen geschliffen (Abschnitt 10). Vor dem Fräsen der Domino-Schlitze und dem Leimen nicht vorschleifen: Die gehobelten Flächen sind die Bezugsflächen für den Anschlag, und Schleifpapier verrundet die Kanten. Von den Stoßflächen nur Staub und Bleistiftreste abwischen.

+ Rahmen für Rahmen, nicht beide gleichzeitig.
+ Trocken stecken, prüfen, dann D3-Leim in Schlitze und auf die Stirnflächen. Nicht zu viel: Beim Zusammenziehen soll nichts in die Rahmenöffnung laufen.
+ Zwingen setzen, je Rahmen vier, an jeder Ecke eine, abwechselnd von vorn und hinten.
+ Diagonalen kontrollieren: A #(masse.diagonal_a) mm, B #(masse.diagonal_b) mm. Einmal verzogen bleibt verzogen – das ist der Moment, in dem es noch zu richten ist.
+ Leimreste mit dem feuchten Lappen abnehmen, Zwingen mindestens 30 Minuten, besser eine Stunde sitzen lassen.

= Kanten runden

Gerundet wird *nach dem Verleimen*, mit *#(masse.kanten_r_text)* auf allen Längskanten – auch über die Stoßfugen hinweg; ein Fräser für alles. Der Rahmen liegt flach auf der Werkbank; die Längskanten laufen in einem Zug an der Führung entlang. Auf der #(masse.staerke)-mm-Fläche bleiben #(masse.kanten_flach_18) mm flach (#(masse.staerke) − 2 × #(masse.kanten_radius)), auf der #(masse.breite)-mm-Fläche #(masse.kanten_flach_40) mm (#(masse.breite) − 2 × #(masse.kanten_radius)); für die Auflagefläche des Bretts ist das reichlich, und eine zweite Radiusgröße bringt keinen Gewinn, sondern nur eine zweite Einstellung.

#table(
  columns: (1.3fr, 1fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Kante*], [*Behandlung*]),
  [Alle Längskanten aller acht Teile], [#(masse.kanten_r_text), in zwei leichten Durchgängen],
  [Ausgenommen: die zwei unten genannten Zonen], [scharf lassen, nur entgraten],
)

#hinweis[
  *Nicht abrunden – vor dem Fräsen abkleben.* Nur diese zwei Zonen bleiben scharf; die Stoßfugen werden mitgerundet:

  - *Je Holm die beiden Längskanten der Innenfläche* (zeigen zur Standmitte), *#(masse.kreuzung_scharf) mm um die Kreuzung*, also #(masse.kreuzung_halb) mm nach jeder Seite: die Kunststoffscheibe (#(masse.scheibe_kunststoff_d) mm) liegt im #(masse.spalt)-mm-Spalt auf #(masse.staerke)-mm-Flächen; eine #(masse.kanten_radius)-mm-Rundung nimmt #(masse.kanten_abtrag) mm weg, die Scheibe läge auf der Wölbung und wirkte beim Klappen als Keil.
  - *Die Gehrungsflächen der Füße*: sie stehen auf dem Boden und sollen voll aufliegen, nur entgraten.

  Zum Abkleben die Bandkante #(masse.kreuzung_halb) mm beiderseits der Kreuzungsmitte auf die Anrisslinie kleben. Nach dem Fräsen das Band abziehen und die freigelegte Kante mit 180er Papier nur entgraten.
]

#figure(
  image("kantenrundung.png", width: 100%),
  caption: [Kantenrundung #(masse.kanten_r_text) nach dem Verleimen. Links: Die Längskanten laufen mit #(masse.kanten_r_text) durch die Stoßfuge. Rechts: In der Ecke erreicht der Fräser nicht den letzten Winkel; dort mit Feile und Schleifpapier nachhelfen. Dunkel: #(masse.kanten_r_text) gerundet.],
)

#figure(
  image("seite.svg"),
  caption: [Der Ständer von der Seite, nach DIN 919-1 bemaßt (Maßstab 1:5): Kreuzung bei #(masse.kreuzung) mm, Auflagen #(masse.auflage_abstand) mm auseinander. Am Holm bleibt die Innenkante #(masse.kreuzung_scharf) mm um die Kreuzung scharf.],
)

Warum die Ausnahme an der Kreuzung: Die Kunststoffscheibe ist #(masse.scheibe_kunststoff_d) mm groß, die Flächen im Spalt sind #(masse.staerke) mm breit, und weil die Holme im #(masse.oeffnung)°-Winkel zusammentreffen, muss die Scheibe in die Schnittfläche zweier #(masse.staerke)-mm-Bänder passen. Da bleibt #(masse.scheibe_luft) mm Luft je Seite. Eine #(masse.kanten_radius)-mm-Rundung nimmt #(masse.kanten_abtrag) mm weg; die Scheibe läge dann auf der Wölbung statt auf der Fläche und würde beim Klappen als Keil wirken.

Die Rundung wird nach dem Verleimen gefräst: Der Rahmen liegt geschlossen auf der Werkbank, die abgeklebten Zonen halten den Fräser von der Kreuzung und den Fußflächen fern; die Stoßfugen werden mitgerundet. In den Ecken erreicht der Fräser nicht den letzten Winkel; dort wird mit einer Feile und 180er Schleifpapier nachgeholfen (nächster Abschnitt).

#hinweis[
  Die 3D-Ansichten und das Modell zeigen die Teile mit scharfen Kanten. Das Modell enthält die acht Domino-Taschen; an einem so ausgearbeiteten Brett lassen sich keine Fräserprofile mehr auswerten, deshalb ist #(masse.kanten_r_text) dort nicht eingezeichnet. Gebaut wird trotzdem gerundet, wie hier beschrieben und in der Detailzeichnung gezeigt.
]

= Ecken nacharbeiten

Der Fräser erreicht in den Ecken nicht den letzten Winkel. Dort mit einer Feile und 180er Schleifpapier nacharbeiten, sodass die Rundung ohne Absatz in die Ecke läuft. Das ist Sichtarbeit, kein Maß.

= Kreuzung bohren

Beide Rahmen wie später im Gebrauch zusammenstellen: Rahmen A mit den Holmen #(masse.spalt) mm neben B, Auflagen *#(masse.auflage_abstand) mm* auseinander. Winkel und Kreuzungshöhe ergeben sich daraus von selbst; zur Kontrolle liegt die Kreuzung #(masse.kreuzung) mm über der Bank.

+ Die Rahmen mit Zwingen und einer quer geschraubten Leiste in dieser Stellung festsetzen, sodass sich nichts mehr verschieben kann.
+ Auf der Außenseite eines Holms den Kreuzungspunkt anreißen: die Höhe wie eben gemessen, quer mittig in der #(masse.staerke)-mm-Fläche (#(masse.halb_staerke) mm von jeder Kante).
+ Ein Bohrmuster aus einem 30 mm dicken Reststück anfertigen (#(masse.loch_dm)-mm-Loch), auf die Stelle zwingen und waagerecht durchbohren: durch #(masse.breite) mm Holm A, den #(masse.spalt)-mm-Spalt und #(masse.breite) mm Holm B, also #(masse.bohrlaenge) mm Holz. Ist der Bohrer zu kurz, von beiden Seiten bohren und die Flucht kontrollieren.
+ Auf der anderen Seite wiederholen. Die beiden Löcher müssen auf gleicher Höhe sitzen, sonst klemmt der Ständer beim Klappen.

= Schleifen und ölen

Jetzt ist der Ständer fertig bis auf die Beschläge – und genau jetzt kommt die Oberfläche, nicht nach der Montage.

+ Eingetrocknete Leimreste vor dem Schleifen entfernen, damit das Papier nicht zusetzt. Mit 120, 180 und 240 schleifen; die Rundungen mit Gefühl und ohne Druck, sonst schleift man sie eckig.
+ Holzöl, einen dünnen Auftrag. Die Bohrlöcher mit einem Wattestäbchen mitnehmen oder abkleben, damit kein Öl hineinläuft.
+ 24 Stunden trocknen lassen.

#hinweis[
  Warum vor den Beschlägen: Öl unter Scheiben und Muttern macht eine Schmiere, die man nie wieder loswird, und die Stoppmuttern sitzen auf geöltem Holz schlechter. Außerdem kommt man an alle Kanten heran, solange keine Gewindestange im Weg ist.
]

= Beschläge montieren

+ Gewindestange auf #(masse.bolzen_len) mm kürzen (Säge oder Trennscheibe), Grat entfernen und die Gewindegänge mit einer aufgedrehten Mutter nachschneiden.
+ Von außen aufstecken: Unterlegscheibe #(masse.scheibe_aussen_d) mm, Holm A, Kunststoffscheibe #(masse.scheibe_kunststoff_d) mm im Spalt, Holm B, Unterlegscheibe #(masse.scheibe_aussen_d) mm, Stoppmutter, Stoppmutter.
+ Die erste Mutter so weit anziehen, dass sich die Rahmen gerade noch von Hand drehen – die Kunststoffscheibe ist die Gleitfläche, nicht das Holz. Dann die zweite Mutter gegen die erste kontern.
+ Beide Kreuzungen gleich einstellen, sonst verwindet sich der Ständer. Danach wird nichts mehr nachgestellt.

= Kette mit Haken

Die Öffnung wird nicht von einem Gurtband, sondern von einer Kette mit Haken begrenzt. Damit lässt sich der Ständer in Stufen aufstellen: Jede Gliedlänge verändert die Öffnung um etwa 1–1,5° und die Brettneigung um knapp 1°.

+ Je eine Ösenschraube in die Mitte der Außenfläche der beiden unteren Streben, etwa 25 mm über der Auflage.
+ Die Kette an einer Öse dauerhaft befestigen; am anderen Ende durch die Öse führen und den Haken in ein Glied einhängen. Welches Glied, bestimmt die Öffnung; der Rest der Kette hängt lose.
+ Zum Klappen den Haken aushängen – die Rahmen lassen sich dann ineinanderlegen.

#hinweis[
  Die Grundstellung ist vorn #(masse.auflage_vorn) mm / hinten #(masse.auflage_hinten) mm bei #(masse.auflage_abstand) mm Auflagenabstand (Brett etwa #(masse.brett_neigung)°). Mit weiterer Öffnung wird der Ständer flacher und tiefer, mit engerer höher und steiler – enger heißt aber auch: die Füße rücken zusammen, und die Standsicherheit nimmt ab. Die genauen Kettenlängen am aufgestellten Ständer prüfen.
]

= Aufstellen und prüfen

#pruefung[Der Ständer steht auf vier Füßen und kippelt nicht.]
#pruefung[Die Auflagen sind #(masse.auflage_abstand) mm auseinander, das Brett liegt vorn etwa #(masse.brett_neigung)° tiefer.]
#pruefung[Die Rahmen drehen sich ohne Werkzeug ineinander, nichts schleift.]
#pruefung[Beide Stoppmuttern sind gekontert und sitzen nach einer Woche noch.]
#pruefung[Die Kette ist eingehängt und hält die Öffnung, bevor der Ständer zu weit aufgeht.]
#pruefung[Das Brett rutscht nicht: notfalls vier Filzgleiter unter die Auflagen.]

= Klappen und Transport

Den Haken der Kette aushängen, dann Rahmen A um die beiden Bolzen in die Öffnung von Rahmen B drehen. Es wird nichts gelöst; Werkzeug braucht nur der Aufbau der Rahmen selbst. Die beiden Rahmen liegen ineinander, das Paket ist etwa #(masse.paket_dicke) mm dick.

= Wenn etwas klemmt

#table(
  columns: (1fr, 1.4fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Beobachtung*], [*Ursache und Abhilfe*]),
  [Der Ständer kippelt], [Fußanschrägung sitzt schief oder auf der falschen Kante; nachschleifen, bis die vier Füße satt aufliegen. Kleine Unebenheiten mit Filzgleitern ausgleichen],
  [Die Rahmen drehen schwer], [Stoppmuttern zu fest; lösen, einstellen, wieder kontern. Prüfen, ob die Kunststoffscheibe im Spalt liegt und nicht zwischen Scheibe und Holm klemmt],
  [Beim Klappen wandert der Spalt], [Löcher stehen nicht parallel; wenn es mehr als einen Millimeter ist, auf 9 mm aufbohren],
  [Der Rahmen ist verzogen], [Diagonale messen; ein Stoß mit Domino richtet sich nicht selbst. Nur über die Zwingen beim Leimen zu korrigieren – danach ist es zu spät],
  [Das Brett wackelt auf den Auflagen], [Auflagen nicht parallel oder ein Rahmen verzogen; Filzgleiter gleichen nur kleine Unterschiede aus],
  [Die Kette hält nicht], [Haken in ein zu weit außen liegendes Glied eingehängt; ein Glied weiter einhängen und die Öffnung prüfen],
)

#pagebreak()

= Anhang

== Maße auf einen Blick

#table(
  columns: (auto, 1fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Größe*], [*Wert*]),
  [Stellmaß (B × T × H)], [#(masse.stellmass_b) × #(masse.stellmass_t) × #(masse.stellmass_h) mm],
  [Rahmen A außen], [#(masse.rahmen_a_b) × #(masse.rahmen_a_h) mm],
  [Rahmen B außen], [#(masse.rahmen_b_b) × #(masse.rahmen_b_h) mm],
  [Alle Bauteile], [#(masse.breite) × #(masse.staerke) mm],
  [Kreuzungshöhe], [#(masse.kreuzung) mm über dem Boden],
  [Auflagen], [vorn #(masse.auflage_vorn) mm, hinten #(masse.auflage_hinten) mm, #(masse.auflage_abstand) mm auseinander],
  [Neigung der Rahmen], [vorn #(masse.neigung_b)°, hinten #(masse.neigung_a)° (Sägeblatt #(masse.saege_b)°/#(masse.saege_a)°, Öffnung etwa #(masse.oeffnung)°)],
  [Neigung der Auflage], [etwa #(masse.brett_neigung)°, vorn tiefer],
  [Vordere Auflage], [2 Klötze #(masse.klotz) × #(masse.klotz), innen unter der oberen Traverse],
  [Untere Streben], [Rahmen B UK #(masse.riegel_b_uk) mm, Rahmen A UK #(masse.riegel_a_uk) mm über dem Fuß (im Ständer #(masse.riegel_a_licht) mm über dem Boden)],
  [Füße], [die unteren Holmenden, vorn #(masse.saege_b)° / hinten #(masse.saege_a)° gesägt (Rahmenneigung #(masse.neigung_b)°/#(masse.neigung_a)°), etwa #(masse.fuss_breite) × #(masse.fuss_tiefe) mm Auflage],
  [Standfläche], [rund #(masse.stand_tiefe_rund) mm tief, vier Füße],
  [Kanten], [Nach dem Verleimen #(masse.kanten_r_text) gerundet; #(masse.kreuzung_scharf) mm um die Kreuzung und die Gehrungsflächen der Füße scharf (abkleben)],
)

== Quellen

- Holz: Regalstollen Buche #(masse.stock_lang) × #(masse.rohbreite) × #(masse.rohstaerke) mm, Bauhaus, 5,60 € je Stück, auf #(masse.breite) × #(masse.staerke) mm gehobelt – `docs/regalstollen-bauhaus.md`
- Beschläge mit Produktlinks und Bestand je Markt – `docs/beschlaege-bauhaus.md`
- Modell und Ansichten – `hackbrettstaender.bup`, `docs/iso.png`, `docs/seite.svg`, `docs/front.png`
- Aufbau von Null – `tools/build_model.py` erzeugt `build.bup.jsonl`, danach `tools/add_dominoes.py` für die acht Dominos
