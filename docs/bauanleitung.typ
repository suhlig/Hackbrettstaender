#set document(title: "Hackbrettständer – Bauanleitung")
#import "vorlagen/briefkopf.typ": geschaeftsbogen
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

Ein faltbarer X-Bock für ein Hackbrett: zwei geschlossene Rahmen aus gehobeltem Buchenleimholz 40 × 18 mm, acht Dominos, zwei Bolzen, zwei Auflageklötze. Etwa ein Tag in der Werkstatt, rund 20 € Material.

#figure(
  image("iso.png", width: 62%),
  caption: [Rahmen A (400 × 865 mm) steht hinten, Rahmen B (484 × 823 mm) liegt vorn und klappt zum Transport in B hinein.],
)

#table(
  columns: (auto, 1fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Größe*], [*Wert*]),
  [Stellmaß], [484 × 369 × 803 mm],
  [Rahmen A / B], [400 × 865 mm / 484 × 823 mm],
  [Querschnitt], [40 × 18 mm, aus 43 × 19 gehobelt],
  [Kreuzung], [353 mm über dem Boden, 2 × Gewindestange M8],
  [Auflagen], [vorn 710, hinten 800 mm, 320 mm auseinander, Brett etwa 15,7° geneigt],
  [Kanten], [Nach dem Verleimen R3 gerundet; 12 mm beiderseits jeder Fuge und 60 mm um die Kreuzung scharf],
)

#block(above: 0.9em, below: 0.3em, text(size: 13.5pt, weight: "bold")[Inhalt])
#show outline.entry: set text(size: 9.5pt)
#outline(title: none, depth: 1)

= Bevor du anfängst

== Holz

Zwei Regalstollen Buche, 2500 × 43 × 19 mm, zusammen 11,20 €. Vor dem Zuschnitt werden sie auf 40 × 18 mm gehobelt. Nach dem Zuschnitt blieben im gebauten Ständer rund 30 cm übrig. Preise, Gewichte und Bestand der Märkte stehen in `docs/regalstollen-bauhaus.md`.

Alle Maße und Fräsungen rechnen mit dem *gehobelten* Querschnitt von 40 × 18 mm. Ein krummer oder verdrehter Stollen wird aussortiert, nicht gerichtet.

== Beschläge und Kleinteile

#table(
  columns: (1fr, auto, auto),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Teil*], [*Menge*], [*Wo*]),
  [Domino 6 × 40 mm], [8], [vorhanden],
  [Gewindestange M8, 1 m], [1], [Bauhaus, Art. 24579829],
  [Kunststoffscheibe 17 × 8,4 mm], [1 Packung (8 Stk.)], [Art. 10776932],
  [Unterlegscheibe 25 × 8,4 mm], [1 Packung (100 Stk.)], [Art. 10826693],
  [Stoppmutter M8, DIN 985, A4], [1 Packung (100 Stk.)], [Art. 30585133],
  [Kette, 3-mm-Glieder, etwa 600 mm], [1], [Eisenwaren],
  [Karabinerhaken oder offener Haken], [1], [Eisenwaren],
  [Ringschraube oder Ösenschraube Ø 4 × 40], [2], [Eisenwaren],
)

Produktlinks, Preise und Bestand der Beschläge: `docs/beschlaege-bauhaus.md`. Je Ständer sind das rund 2,50 € Beschläge.

== Werkzeug

- Dominofräse DF 500, Fräser 6 mm, Queranschlag
- Kreissäge mit Winkelanschlag, Blatt um 24° und 22° schwenkbar
- Oberfräse mit Rundungsfräser *R3*
- Bohrmaschine, 8,5-mm-Holzbohrer, mindestens 110 mm lang (oder von beiden Seiten bohren)
- Vier lange Schraubzwingen, Anschlagwinkel, Maßband, Streichmaß, Bleistift
- Feile (halbrund oder fein), Schleifpapier 120/180/240, Öl oder Wachs
- 13er Schlüssel oder Ratsche für M8

= Zuschnitt

#table(
  columns: (1fr, auto, auto, auto),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Teil*], [*Länge*], [*Querschnitt*], [*Stück*]),
  [Traverse A, oben], [400 mm], [40 × 18 mm], [1],
  [Riegel A, unten zwischen den Holmen], [320 mm], [40 × 18 mm], [1],
  [Holm A, links und rechts], [825 mm], [40 × 18 mm], [2],
  [Traverse B, oben], [484 mm], [40 × 18 mm], [1],
  [Riegel B, unten zwischen den Holmen], [404 mm], [40 × 18 mm], [1],
  [Holm B, links und rechts], [783 mm], [40 × 18 mm], [2],
  [Klötze, aus demselben Stollen], [40 × 40 mm], [40 × 18 mm], [2],
)

Die Holme reichen vom Boden bis zur oberen Traverse und sind um deren Breite kürzer als die Rahmenhöhe: 865 − 40 = 825 und 823 − 40 = 783 mm. Die unteren Streben sitzen zwischen ihnen: 400 − 80 = 320 und 484 − 80 = 404 mm. Die Strebe von Rahmen B sitzt 80 mm über dem Fuß. Die Strebe von Rahmen A sitzt 136 mm über dem Fuß; Rahmen A steht unten vorn, deshalb liegt seine Strebe im aufgestellten Ständer 120 mm über dem Boden und die Füße haben darunter Platz.

Aufteilung auf zwei Stollen, jeweils erst ein Ende putzen:

- Stollen 1: 832 (Holm A, 825 + 7 mm Gehrung) + 791 (Holm B, 783 + 8 mm Gehrung) + 484 (Traverse B) + 320 (Riegel A) + 40 (Klotz)
- Stollen 2: 832 (Holm A) + 791 (Holm B) + 404 (Riegel B) + 400 (Traverse A) + 40 (Klotz)

Die Schnittenden müssen winklig sein, weil die Teile satt aufeinander stoßen. Teile beschriften: A oder B, und an den Holmen das Fußende und die Neigung markieren (A hinten 22°, B vorn 24°). Die Gehrung wird direkt auf das Fertigmaß geschnitten (Abschnitt 5); bis zur langen Gehrungskante braucht ein Holmende deshalb 8 bzw. 7 mm mehr, das sind die 791 und 832 in der Aufteilung. Die Längen in der Tabelle sind die fertigen Maße.

Die nächsten beiden Seiten zeigen jeden Rahmen in seiner Ebene (true shape) im Maßstab 1:6, so wie er flach auf der Werkbank liegt. Die gestrichelten Rechtecke sind die Domino-Taschen; die Maße sind die Fertigmaße, gemessen an der kurzen Gehrungsseite.

#pagebreak()
#figure(
  image("rahmen-a.svg"),
  caption: [Rahmen A (hinten) in seiner Ebene, Maßstab 1:6. Gestrichelt die vier Domino-Taschen; oben sitzen sie in Holm und Traverse, unten in Holm und Riegel. Rot markiert sind die Zonen, die nach dem Verleimen scharf bleiben und vor dem Fräsen abgeklebt werden. Gezeigt ist der flache Rahmen vor dem Gehrungsschnitt.],
)

#pagebreak()
#figure(
  image("rahmen-b.svg"),
  caption: [Rahmen B (vorn) in seiner Ebene, Maßstab 1:6. Die beiden Klötze 40 × 40 mm liegen hinter den Holmen unter der oberen Traverse. Die untere Strebe sitzt hier 80 mm über dem Fuß. Rot markiert sind die nach dem Verleimen scharf bleibenden Zonen.],
)

= Ecken: Dominos

Jede der acht Ecken ist ein stumpfer Stoß mit einem Domino 6 × 40 mm, je 20 mm in beiden Teilen. Der Domino steht in der Rahmenebene, also längs in den Holmen und quer in den Riegeln.

- In der *18-mm-Dicke* liegt er mittig: 9 mm von jeder Fläche, 6 mm Fleisch je Seite.
- In der *40-mm-Richtung* liegt er mittig: Mittellinie 20 mm von jeder Kante, der 20 mm breite Schlitz beginnt 10 mm von der Kante.
- An den *oberen* Ecken stößt der Holm mit der Stirnfläche gegen die Traverse: Schlitzmitte 20 mm vom Traversenende.
- An den *unteren* Ecken stößt der Riegel mit der Stirnfläche gegen die Innenfläche des Holms: Schlitzmitte 20 mm über der Riegelunterkante, also hinten 156 mm, vorn 100 mm über dem Fuß.

+ Die Mittellinien anreißen: an der Holmstirnfläche 20 mm von beiden Kanten, an der Traverse 20 mm vom Ende, am Riegel 20 mm von seiner Unterkante, am Holm hinten 156 mm, vorn 100 mm über dem Fußende.
+ DF 500 mit 6-mm-Fräser, Tiefe 20 mm, Anschlag auf 9 mm, Queranschlag auf die angerissene Linie.
+ Je Ecke einen der beiden Schlitze auf „breit“ fräsen, damit die Ecke ohne Zwang zusammenrutscht.
+ Alle acht Ecken trocken stecken und prüfen: Die Rahmen müssen sich ohne Nachdruck schließen, die Kanten bündig stehen.

= Probelauf

Jeden Rahmen trocken stecken, mit zwei Zwingen zusammenhalten und die Diagonalen messen, denn ein Stoß mit Domino richtet sich nicht von selbst aus: Rahmen A 953 mm, Rahmen B 955 mm. Weicht eine Diagonale ab, sitzt ein Domino nicht mittig – lieber jetzt nacharbeiten als nach dem Leimen.

Der Rahmen steht dabei auf den Holmenden; erst nach dem Anschrägen (nächster Abschnitt) liegt er flächig auf.

= Füße

Die Füße sind die unteren Enden der vier Holme. Eine Strebe am Boden gibt es nicht – die untere Strebe von Rahmen A sitzt im aufgestellten Ständer 120 mm über dem Boden, weil Rahmen A unten vorn steht und die Füße darunter Platz haben; die Strebe von Rahmen B sitzt 80 mm über dem Fuß. Deshalb steht der Ständer auf vier Punkten wie ein Stuhl und nicht auf einer langen Kante, die auf keinem realen Boden satt aufliegt.

Weil die Rahmen geneigt stehen, liegt ein rechtwinklig abgesägtes Holmende sonst nur auf einer Kante auf. Jedes untere Holmende wird deshalb mit geneigtem Sägeblatt quer zur 18-mm-Dicke angeschnitten – hinten (Rahmen A) 22°, vorn (Rahmen B) 24°:

- Sägeblatt auf 24° (Holm B) bzw. 22° (Holm A) stellen; die Rahmenneigung ist 24,3° bzw. 21,8°, über die 40 mm Auflage macht die Rundung weniger als 0,2 mm aus.
- Den Holm flach auf die 40-mm-Fläche legen und das Ende so kürzen, dass die kurze Seite 783 mm (Holm B) bzw. 825 mm (Holm A) misst.
- Welche Seite tief liegt, zeigt der Probelauf: In der geneigten Lage berührt nur eine Kante den Boden; der Schnitt nimmt sie weg.
- Nach dem Schnitt liegt die Gehrungsfläche im aufgestellten Ständer waagerecht auf.

#figure(
  image("fussgehrung.png", width: 80%),
  caption: [Holmende isometrisch. Das Sägeblatt steht auf 24° (vorn) bzw. 22° (hinten); die Rahmenneigung rechnet sich zu 24,3° bzw. 21,8°, die Rundung liegt unter 0,2 mm. Gestrichelt die ursprüngliche Stirnfläche, an der der Winkel gemessen wird. Die Länge folgt aus dem Zuschnitt.],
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
+ Diagonalen kontrollieren: A 953 mm, B 955 mm. Einmal verzogen bleibt verzogen – das ist der Moment, in dem es noch zu richten ist.
+ Leimreste mit dem feuchten Lappen abnehmen, Zwingen mindestens 30 Minuten, besser eine Stunde sitzen lassen.

= Kanten runden

Gerundet wird *nach dem Verleimen*, mit *R3* auf allen Längskanten – ein Fräser für alles. Der Rahmen liegt flach auf der Werkbank; die Längskanten laufen in einem Zug an der Führung entlang. Auf der 18-mm-Fläche bleiben 12 mm flach (18 − 2 × 3), auf der 40-mm-Fläche 34 mm (40 − 2 × 3); für die Auflagefläche des Bretts ist das reichlich, und eine zweite Radiusgröße bringt keinen Gewinn, sondern nur eine zweite Einstellung.

#table(
  columns: (1.3fr, 1fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Kante*], [*Behandlung*]),
  [Alle Längskanten aller acht Teile], [R3, in zwei leichten Durchgängen],
  [Ausgenommen: die drei unten abgeklebten Zonen], [scharf lassen, nur entgraten],
)

#hinweis[
  *Nicht abrunden – vor dem Fräsen abkleben.* Diese drei Zonen bleiben scharf:

  - *12 mm beiderseits jeder Stoßfuge*, an jeder Kante, die dort endet oder über die Fuge läuft: dort abkleben, damit der Fräser nicht in die Fugenlinie schneidet. Die Fuge bleibt messerscharf und voll.
  - *Je Holm die beiden Längskanten der Innenfläche* (zeigen zur Standmitte), *60 mm um die Kreuzung*, also 30 mm nach jeder Seite: die Kunststoffscheibe (17 mm) liegt im 2-mm-Spalt auf 18-mm-Flächen; eine 3-mm-Rundung nimmt 6 mm weg, die Scheibe läge auf der Wölbung und wirkte beim Klappen als Keil.
  - *Die Gehrungsflächen der Füße*: sie stehen auf dem Boden und sollen voll aufliegen, nur entgraten.

  Zum Abkleben die Bandkante auf die Anrisslinie kleben: 12 mm von jeder Stoßfuge (bei einer Kante, die über die Fuge läuft, auf beiden Seiten) bzw. 30 mm beiderseits der Kreuzungsmitte. Nach dem Fräsen das Band abziehen und die freigelegte Kante mit 180er Papier nur entgraten.
]

#figure(
  image("kantenrundung.png", width: 100%),
  caption: [Kantenrundung R3 nach dem Verleimen. Links: An der Stoßfuge sind 12 mm beiderseits abgeklebt und bleiben scharf; die Längskanten davor und danach laufen mit R3 durch. Rechts: In der Ecke erreicht der Fräser nicht den letzten Winkel; dort mit Feile und Schleifpapier nachhelfen. Rot: abkleben und scharf lassen. Dunkel: R3 gerundet.],
)

#figure(
  image("seite.png", width: 58%),
  caption: [Der Ständer von der Seite: Kreuzung bei 353 mm, Auflagen 320 mm auseinander. Am Holm bleibt die Innenkante 60 mm um die Kreuzung scharf.],
)

Warum die Ausnahme an der Kreuzung: Die Kunststoffscheibe ist 17 mm groß, die Flächen im Spalt sind 18 mm breit, und weil die Holme im 46°-Winkel zusammentreffen, muss die Scheibe in die Schnittfläche zweier 18-mm-Bänder passen. Da bleibt 0,5 mm Luft je Seite. Eine 3-mm-Rundung nimmt 6 mm weg; die Scheibe läge dann auf der Wölbung statt auf der Fläche und würde beim Klappen als Keil wirken.

Die Rundung wird nach dem Verleimen gefräst: Der Rahmen liegt geschlossen auf der Werkbank, die abgeklebten Zonen halten den Fräser von den Fugen, der Kreuzung und den Fußflächen fern. In den Ecken erreicht der Fräser nicht den letzten Winkel; dort wird mit einer Feile und 180er Schleifpapier nachgeholfen (nächster Abschnitt).

#hinweis[
  Die 3D-Ansichten und das Modell zeigen die Teile mit scharfen Kanten. Das Modell enthält die acht Domino-Taschen; an einem so ausgearbeiteten Brett lassen sich keine Fräserprofile mehr auswerten, deshalb ist R3 dort nicht eingezeichnet. Gebaut wird trotzdem gerundet, wie hier beschrieben und in der Detailzeichnung gezeigt.
]

= Ecken nacharbeiten

Der Fräser erreicht in den Ecken nicht den letzten Winkel. Dort mit einer Feile und 180er Schleifpapier nacharbeiten, sodass die Rundung ohne Absatz in die Ecke läuft. Das ist Sichtarbeit, kein Maß.

= Kreuzung bohren

Beide Rahmen wie später im Gebrauch zusammenstellen: Rahmen A mit den Holmen 2 mm neben B, Auflagen *320 mm* auseinander. Winkel und Kreuzungshöhe ergeben sich daraus von selbst; zur Kontrolle liegt die Kreuzung 353 mm über der Bank.

+ Die Rahmen mit Zwingen und einer quer geschraubten Leiste in dieser Stellung festsetzen, sodass sich nichts mehr verschieben kann.
+ Auf der Außenseite eines Holms den Kreuzungspunkt anreißen: die Höhe wie eben gemessen, quer mittig in der 18-mm-Fläche (9 mm von jeder Kante).
+ Ein Bohrmuster aus einem 30 mm dicken Reststück anfertigen (8,5-mm-Loch), auf die Stelle zwingen und waagerecht durchbohren: durch 40 mm Holm A, den 2-mm-Spalt und 40 mm Holm B, also 82 mm Holz. Ist der Bohrer zu kurz, von beiden Seiten bohren und die Flucht kontrollieren.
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

+ Gewindestange auf 110 mm kürzen (Säge oder Trennscheibe), Grat entfernen und die Gewindegänge mit einer aufgedrehten Mutter nachschneiden.
+ Von außen aufstecken: Unterlegscheibe 25 mm, Holm A, Kunststoffscheibe 17 mm im Spalt, Holm B, Unterlegscheibe 25 mm, Stoppmutter, Stoppmutter.
+ Die erste Mutter so weit anziehen, dass sich die Rahmen gerade noch von Hand drehen – die Kunststoffscheibe ist die Gleitfläche, nicht das Holz. Dann die zweite Mutter gegen die erste kontern.
+ Beide Kreuzungen gleich einstellen, sonst verwindet sich der Ständer. Danach wird nichts mehr nachgestellt.

= Kette mit Haken

Die Öffnung wird nicht von einem Gurtband, sondern von einer Kette mit Haken begrenzt. Damit lässt sich der Ständer in Stufen aufstellen: Jede Gliedlänge verändert die Öffnung um etwa 1–1,5° und die Brettneigung um knapp 1°.

+ Je eine Ösenschraube in die Mitte der Außenfläche der beiden unteren Streben, etwa 25 mm über der Auflage.
+ Die Kette an einer Öse dauerhaft befestigen; am anderen Ende durch die Öse führen und den Haken in ein Glied einhängen. Welches Glied, bestimmt die Öffnung; der Rest der Kette hängt lose.
+ Zum Klappen den Haken aushängen – die Rahmen lassen sich dann ineinanderlegen.

#hinweis[
  Die Grundstellung ist vorn 710 mm / hinten 800 mm bei 320 mm Auflagenabstand (Brett etwa 15,7°). Mit weiterer Öffnung wird der Ständer flacher und tiefer, mit engerer höher und steiler – enger heißt aber auch: die Füße rücken zusammen, und die Standsicherheit nimmt ab. Die genauen Kettenlängen am aufgestellten Ständer prüfen.
]

= Aufstellen und prüfen

#pruefung[Der Ständer steht auf vier Füßen und kippelt nicht.]
#pruefung[Die Auflagen sind 320 mm auseinander, das Brett liegt vorn etwa 15,7° tiefer.]
#pruefung[Die Rahmen drehen sich ohne Werkzeug ineinander, nichts schleift.]
#pruefung[Beide Stoppmuttern sind gekontert und sitzen nach einer Woche noch.]
#pruefung[Die Kette ist eingehängt und hält die Öffnung, bevor der Ständer zu weit aufgeht.]
#pruefung[Das Brett rutscht nicht: notfalls vier Filzgleiter unter die Auflagen.]

= Klappen und Transport

Den Haken der Kette aushängen, dann Rahmen A um die beiden Bolzen in die Öffnung von Rahmen B drehen. Es wird nichts gelöst; Werkzeug braucht nur der Aufbau der Rahmen selbst. Die beiden Rahmen liegen ineinander, das Paket ist etwa 38 mm dick.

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
  [Stellmaß (B × T × H)], [484 × 369 × 803 mm],
  [Rahmen A außen], [400 × 865 mm],
  [Rahmen B außen], [484 × 823 mm],
  [Alle Bauteile], [40 × 18 mm],
  [Kreuzungshöhe], [353 mm über dem Boden],
  [Auflagen], [vorn 710 mm, hinten 800 mm, 320 mm auseinander],
  [Neigung der Rahmen], [vorn 24,3°, hinten 21,8° (Sägeblatt 24°/22°, Öffnung etwa 46°)],
  [Neigung der Auflage], [etwa 15,7°, vorn tiefer],
  [Vordere Auflage], [2 Klötze 40 × 40, innen unter der oberen Traverse],
  [Untere Streben], [Rahmen B UK 80 mm, Rahmen A UK 136 mm über dem Fuß (im Ständer 120 mm über dem Boden)],
  [Füße], [die unteren Holmenden, vorn 24° / hinten 22° gesägt (Rahmenneigung 24,3°/21,8°), etwa 40 × 20 mm Auflage],
  [Standfläche], [rund 370 mm tief, vier Füße],
  [Kanten], [Nach dem Verleimen R3; 12 mm beiderseits der Fugen und 60 mm um die Kreuzung scharf],
)

== Quellen

- Holz: Regalstollen Buche 2500 × 43 × 19 mm, Bauhaus, 5,60 € je Stück, auf 40 × 18 mm gehobelt – `docs/regalstollen-bauhaus.md`
- Beschläge mit Produktlinks und Bestand je Markt – `docs/beschlaege-bauhaus.md`
- Modell und Ansichten – `hackbrettstaender.bup`, `docs/iso.png`, `docs/seite.png`, `docs/front.png`
- Aufbau von Null – `tools/build_model.py` erzeugt `build.bup.jsonl`, danach `tools/add_dominoes.py` für die acht Dominos
