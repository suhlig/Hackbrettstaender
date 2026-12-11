#set document(title: "Hackbrettständer – Bauanleitung")
#set page(
  paper: "a4",
  margin: (x: 20mm, top: 16mm, bottom: 18mm),
  numbering: "1",
  header: context {
    let page-number = counter(page).get().first()
    if page-number > 1 {
      set text(size: 8pt, fill: luma(100))
      grid(
        columns: (1fr, auto),
        [Hackbrettständer – Bauanleitung],
        [Seite #page-number],
      )
    }
  },
)
#set text(size: 10.5pt, lang: "de")
#set par(leading: 0.62em, spacing: 1.05em)
#set heading(numbering: "1.")

#show heading.where(level: 1): set text(size: 13.5pt)
#show heading.where(level: 1): set block(above: 1.3em, below: 0.55em)
#show heading.where(level: 2): set text(size: 11pt, weight: "bold")
#show heading.where(level: 2): set block(above: 1em, below: 0.3em)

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

Ein faltbarer X-Bock für ein Hackbrett: zwei geschlossene Rahmen aus 19 × 43 mm Buchenleimholz, acht Dominos, zwei Bolzen. Etwa ein Tag in der Werkstatt, rund 20 € Material.

#figure(
  image("iso.png", width: 62%),
  caption: [Rahmen A (900 × 800 mm) steht hinten, Rahmen B (810 × 710 mm) liegt vorn und klappt zum Transport in A hinein.],
)

#table(
  columns: (auto, 1fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Größe*], [*Wert*]),
  [Stellmaß], [900 × 416 × 693 mm],
  [Rahmen A / B], [900 × 800 mm / 810 × 710 mm],
  [Querschnitt], [43 × 19 mm, alles aus Regalstollen],
  [Kreuzung], [325 mm über dem Boden, 2 × Gewindestange M8],
  [Auflagen], [374 mm auseinander, Brett etwa 12° geneigt],
  [Kanten], [R3 gerundet, an der Kreuzung und den Fugen scharf],
)

= Bevor du anfängst

== Holz

Drei Regalstollen Buche, 2500 × 43 × 19 mm, zusammen 16,80 €. Preise, Gewichte und Bestand der Märkte stehen in `docs/regalstollen-bauhaus.md`.

Die Brettbreite und die Stärke nicht nachhobeln: Alle Maße und alle Fräsungen rechnen mit genau diesem Querschnitt. Ein krummer oder verdrehter Stollen wird aussortiert, nicht gerichtet.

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
- Kreissäge mit Winkelanschlag, Blatt um 30° schwenkbar
- Oberfräse mit Rundungsfräser *R3*
- Bohrmaschine, 8,5-mm-Holzbohrer, mindestens 100 mm lang
- Vier lange Schraubzwingen, Anschlagwinkel, Maßband, Streichmaß, Bleistift
- Stemmeisen 6–10 mm, Schleifpapier 120/180/240, Öl oder Wachs
- 13er Schlüssel oder Ratsche für M8

= Zuschnitt

#table(
  columns: (1fr, auto, auto, auto),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Teil*], [*Länge*], [*Querschnitt*], [*Stück*]),
  [Traverse A, oben], [900 mm], [43 × 19 mm], [1],
  [Riegel A, unten zwischen den Stielen], [814 mm], [43 × 19 mm], [1],
  [Stiel A, links und rechts], [757 mm], [43 × 19 mm], [2],
  [Traverse B, oben], [810 mm], [43 × 19 mm], [1],
  [Riegel B, unten zwischen den Stielen], [724 mm], [43 × 19 mm], [1],
  [Stiel B, links und rechts], [667 mm], [43 × 19 mm], [2],
)

Die Stiele reichen vom Boden bis zur oberen Traverse und sind um deren Stärke kürzer als die Rahmenhöhe: 800 − 43 = 757 und 710 − 43 = 667 mm. Die untere Strebe sitzt zwischen ihnen: 900 − 86 = 814 und 810 − 86 = 724 mm; ihre Unterkante liegt 80 mm über dem Boden, darunter stehen die Füße.

Aufteilung auf drei Stollen, jeweils erst ein Ende putzen:

- Stollen 1: 900 + 814 + 757 = 2471 mm
- Stollen 2: 810 + 724 + 757 = 2291 mm
- Stollen 3: 667 + 667 = 1334 mm

Die Schnittenden müssen winklig sein, weil die Teile satt aufeinander stoßen. Teile beschriften: A oder B, und an den Stielen das Fußende markieren. Dort kommen 11 mm Zugabe für die Gehrung dazu (Abschnitt 5); die Längen in der Tabelle sind die fertigen Maße.

= Ecken: Dominos

Jede der acht Ecken ist ein stumpfer Stoß mit einem Domino 6 × 40 mm, je 20 mm in beiden Teilen. Der Domino steht in der Rahmenebene, also längs in den Stielen und quer in den Riegeln.

- In der *19-mm-Dicke* liegt er mittig: 9,5 mm von jeder Fläche, 6,5 mm Fleisch je Seite.
- In der *43-mm-Richtung* liegt er mittig: Mittellinie 21,5 mm von jeder Kante, der 20 mm breite Schlitz beginnt 11,5 mm von der Kante.
- An den *oberen* Ecken stößt der Stiel mit der Stirnfläche gegen die Traverse: Schlitzmitte 21,5 mm vom Traversenende.
- An den *unteren* Ecken stößt der Riegel mit der Stirnfläche gegen die Innenfläche des Stiels: Schlitzmitte 21,5 mm über der Riegelunterkante, also 101,5 mm über dem Fuß.

+ Die Mittellinien anreißen: an der Stielstirnfläche 21,5 mm von beiden Kanten, an der Traverse 21,5 mm vom Ende, am Riegel 21,5 mm von seiner Unterkante, am Stiel 101,5 mm über dem Fußende.
+ DF 500 mit 6-mm-Fräser, Tiefe 20 mm, Anschlag auf 9,5 mm, Queranschlag auf die angerissene Linie.
+ Je Ecke einen der beiden Schlitze auf „breit“ fräsen, damit die Ecke ohne Zwang zusammenrutscht.
+ Alle acht Ecken trocken stecken und prüfen: Die Rahmen müssen sich ohne Nachdruck schließen, die Kanten bündig stehen.

= Probelauf

Jeden Rahmen trocken stecken, mit zwei Zwingen zusammenhalten und die Diagonalen messen, denn ein Stoß mit Domino richtet sich nicht von selbst aus: Rahmen A 1204 mm, Rahmen B 1077 mm. Weicht eine Diagonale ab, sitzt ein Domino nicht mittig – lieber jetzt nacharbeiten als nach dem Leimen.

Der Rahmen steht dabei auf den Stielenden; erst nach dem Anschrägen (nächster Abschnitt) liegt er flächig auf.

= Füße

Die Füße sind die unteren Enden der vier Stiele. Eine Strebe am Boden gibt es nicht – die untere Strebe sitzt 80 mm darüber, deshalb steht der Ständer auf vier Punkten wie ein Stuhl und nicht auf einer 900 mm langen Kante, die auf keinem realen Boden satt aufliegt.

Weil der Rahmen 30° geneigt steht, liegt ein rechtwinklig abgesägtes Stielende sonst nur auf einer Kante auf. Jedes untere Stielende wird deshalb auf 30° angeschrägt:

- Der Schnitt geht quer zur 19-mm-Dicke und nimmt an der tiefsten Kante 11 mm weg; danach liegt eine 43 × 22 mm große waagerechte Fläche auf.
- Zugabe beim Zuschnitt: 11 mm auf die Länge (768 bzw. 678 mm); nach dem Schnitt misst die kurze Seite 757 bzw. 667 mm.
- Kreissäge: Blatt auf 30° kippen, Stiel flach auf die 43-mm-Fläche legen und das Ende an der kürzeren Seite auf Maß kürzen.
- Welche Seite tief liegt, zeigt der Probelauf: In der 30°-Lage berührt nur eine Kante den Boden, und die wird weggenommen.

#figure(
  block(width: 100%, height: 46mm, {
    let p(x, y) = (x * 1.9mm, y * 1.9mm)
    place(top + left, pad(left: 6mm, top: 6mm, polygon(
      fill: luma(232), stroke: 0.7pt,
      p(11, 0), p(62, 0), p(62, 19), p(0, 19),
    )))
    place(top + left, pad(left: 1mm, top: 20mm, text(size: 8pt)[30°]))
    place(top + left, pad(left: 26mm, top: 1mm, text(size: 8pt)[11 mm]))
    place(top + left, pad(left: 118mm, top: 14mm, text(size: 8pt)[19 mm]))
    place(top + left, pad(left: 34mm, top: 22mm, text(size: 8pt)[Auflage 22 mm]))
  }),
  caption: [Stielende im Schnitt, 19 mm dick und 43 mm breit. Das Blatt steht 30° und nimmt 11 mm der Länge weg; die Schnittfläche wird 22 mm breit und liegt im aufgestellten Ständer waagerecht auf.],
)

Kontrolle: Beide Rahmen aufstellen; jeder muss satt und ohne Kippeln auf der Bank stehen, die Auflage ist 43 × 22 mm groß. Ein Lineal unter der Strebe muss Luft haben.

#hinweis[
  Warum die Strebe hochsitzt: Auf einer 900 mm langen Kante liegt kein Boden satt, irgendwo hebt immer eine Unebenheit den ganzen Rahmen an. Mit vier kurzen Füßen an den Ecken steht der Ständer wie ein Stuhl; ein Restkippeln gleichen vier Filzgleiter aus. Außerdem liegt die Strebe nicht im Wasser und nicht im Schmutz.
]

= Kanten runden

Gerundet wird mit *R3* auf allen Längskanten – ein Fräser für alles. Auf der 19-mm-Fläche bleiben 13 mm flach, auf der 43-mm-Fläche 37 mm; für die Auflagefläche des Bretts ist das reichlich, und eine zweite Radiusgröße bringt keinen Gewinn, sondern nur eine zweite Einstellung.

#table(
  columns: (1.3fr, 1fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Kante*], [*Behandlung*]),
  [Alle Längskanten aller acht Teile], [R3, in zwei leichten Durchgängen],
  [Die zwei Längskanten der Stiel-Innenfläche (zeigt zur Standmitte), 60 mm um die Kreuzung], [scharf lassen, nur entgraten],
  [12 mm vor jeder Stoßfuge], [Rundung auslaufen lassen],
  [Die Gehrungsflächen der Füße], [scharf lassen, darauf steht der Ständer],
)

#figure(
  image("seite.png", width: 58%),
  caption: [Der Ständer von der Seite: Kreuzung bei 325 mm, Auflagen 374 mm auseinander.],
)

Warum die Ausnahme an der Kreuzung: Die Kunststoffscheibe ist 17 mm groß, die Flächen im Spalt sind 19 mm breit, und weil die Stiele im 60°-Winkel zusammentreffen, muss die Scheibe in die Schnittfläche zweier 19-mm-Bänder passen. Da bleibt 1 mm Luft je Seite. Eine 3-mm-Rundung nimmt 6 mm weg; die Scheibe läge dann auf der Wölbung statt auf der Fläche und würde beim Klappen als Keil wirken.

Die Rundung vor dem Verleimen zu fräsen hat einen Grund: Nach dem Zusammenbau kommt der Fräser nicht mehr in die Innenwinkel der Rahmen.

#hinweis[
  Die Bilder in dieser Anleitung zeigen die Teile mit scharfen Kanten. Das Modell enthält die acht Domino-Taschen; BenchUp rechnet an einem so ausgearbeiteten Brett keine Fräserprofile mehr, deshalb ist R3 dort nicht eingezeichnet. Gebaut wird trotzdem gerundet, so wie hier beschrieben.
]

= Verleimen

Vorher alle Teile mit 120er und 180er Papier schleifen; an die Stoßflächen kommt kein Öl, dort muss der Leim auf blankem Holz sitzen.

+ Rahmen für Rahmen, nicht beide gleichzeitig.
+ Trocken stecken, prüfen, dann D3-Leim in Schlitze und auf die Stirnflächen. Nicht zu viel: Beim Zusammenziehen soll nichts in die Rahmenöffnung laufen.
+ Zwingen setzen, je Rahmen vier, an jeder Ecke eine, abwechselnd von vorn und hinten.
+ Diagonalen kontrollieren: A 1204 mm, B 1077 mm. Einmal verzogen bleibt verzogen – das ist der Moment, in dem es noch zu richten ist.
+ Leimreste mit dem feuchten Lappen abnehmen, Zwingen mindestens 30 Minuten, besser eine Stunde sitzen lassen.

= Ecken nachziehen

An jeder Ecke liegen 12 mm, an denen die Rundung ausgelaufen ist. Mit dem Stemmeisen von der Fuge zur Rundung hin nachschneiden und mit 180er Papier beischleifen, sodass die Rundung ohne Absatz in die Ecke läuft. Das ist Sichtarbeit, kein Maß.

= Kreuzung bohren

Beide Rahmen wie später im Gebrauch zusammenstellen: Rahmen B mittig in A, Auflagen *374 mm* auseinander. Winkel und Kreuzungshöhe ergeben sich daraus von selbst; zur Kontrolle liegt die Kreuzung 325 mm über der Bank.

+ Die Rahmen mit Zwingen und einer quer geschraubten Leiste in dieser Stellung festsetzen, sodass sich nichts mehr verschieben kann.
+ Auf der Außenseite eines Stiels den Kreuzungspunkt anreißen: die Höhe wie eben gemessen, quer mittig in der 19-mm-Fläche (9,5 mm von jeder Kante).
+ Ein Bohrmuster aus einem 30 mm dicken Reststück anfertigen (8,5-mm-Loch), auf die Stelle zwingen und waagerecht durchbohren: durch 43 mm Stiel A, den 2-mm-Spalt und 43 mm Stiel B, also 88 mm Holz. Ist der Bohrer zu kurz, von beiden Seiten bohren und die Flucht kontrollieren.
+ Auf der anderen Seite wiederholen. Die beiden Löcher müssen auf gleicher Höhe sitzen, sonst klemmt der Ständer beim Klappen.

= Schleifen und ölen

Jetzt ist der Ständer fertig bis auf die Beschläge – und genau jetzt kommt die Oberfläche, nicht nach der Montage.

+ Schliff 240, die Rundungen mit Gefühl und ohne Druck, sonst schleift man sie eckig.
+ Hartöl oder Wachs, zwei dünne Aufträge. Die Bohrlöcher mit einem Wattestäbchen mitnehmen oder abkleben, damit kein Öl hineinläuft.
+ Über Nacht trocknen lassen.

#hinweis[
  Warum vor den Beschlägen: Öl unter Scheiben und Muttern macht eine Schmiere, die man nie wieder loswird, und die Stoppmuttern sitzen auf geöltem Holz schlechter. Außerdem kommt man an alle Kanten heran, solange keine Gewindestange im Weg ist.
]

= Beschläge montieren

+ Gewindestange auf 120 mm kürzen (Säge oder Trennscheibe), Grat entfernen und die Gewindegänge mit einer aufgedrehten Mutter nachschneiden.
+ Von außen aufstecken: Unterlegscheibe 25 mm, Stiel A, Kunststoffscheibe 17 mm im Spalt, Stiel B, Unterlegscheibe 25 mm, Stoppmutter, Stoppmutter.
+ Die erste Mutter so weit anziehen, dass sich die Rahmen gerade noch von Hand drehen – die Kunststoffscheibe ist die Gleitfläche, nicht das Holz. Dann die zweite Mutter gegen die erste kontern.
+ Beide Kreuzungen gleich einstellen, sonst verwindet sich der Ständer. Danach wird nichts mehr nachgestellt.

= Kette mit Haken

Die Öffnung wird nicht von einem Gurtband, sondern von einer Kette mit Haken begrenzt. Damit lässt sich der Ständer in Stufen aufstellen: Jede Gliedlänge verändert die Öffnung um etwa 1,5° und die Brettneigung um knapp 1°.

+ Je eine Ösenschraube in die Mitte der Außenfläche der beiden unteren Streben, etwa 25 mm über der Auflage.
+ Die Kette an einer Öse dauerhaft befestigen; am anderen Ende durch die Öse führen und den Haken in ein Glied einhängen. Welches Glied, bestimmt die Öffnung; der Rest der Kette hängt lose.
+ Zum Klappen den Haken aushängen – die Rahmen lassen sich dann ineinanderlegen.

#table(
  columns: (auto, auto, auto, auto, auto),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header(
    [*Öffnung je Rahmen*], [*Kette zwischen den Ösen*], [*Auflagen*], [*Höhe hinten*], [*Brettneigung*],
  ),
  [25°], [340 mm], [316 mm], [721 mm], [14,5°],
  [27,5°], [368 mm], [345 mm], [706 mm], [13,0°],
  [30°], [397 mm], [374 mm], [689 mm], [11,9°],
  [32,5°], [426 mm], [402 mm], [672 mm], [10,7°],
  [35°], [455 mm], [429 mm], [652 mm], [9,7°],
)

Die Werte sind aus der Modellgeometrie gerechnet; am fertigen Ständer gemessen sind sie ein paar Millimeter anders. Die 30°-Zeile ist die Ausgangsstellung. Mit weiterer Öffnung wird der Ständer flacher und tiefer, mit engerer höher und steiler – enger heißt aber auch: die Füße rücken zusammen, und die Standsicherheit nimmt ab. Unter 25° würde ich nicht gehen.

= Aufstellen und prüfen

#pruefung[Der Ständer steht auf vier Füßen und kippelt nicht.]
#pruefung[Die Auflagen sind 374 mm auseinander, das Brett liegt vorn etwa 12° tiefer.]
#pruefung[Die Rahmen drehen sich ohne Werkzeug ineinander, nichts schleift.]
#pruefung[Beide Stoppmuttern sind gekontert und sitzen nach einer Woche noch.]
#pruefung[Die Kette ist eingehängt und hält die Öffnung, bevor der Ständer zu weit aufgeht.]
#pruefung[Das Brett rutscht nicht: notfalls vier Filzgleiter unter die Auflagen.]

= Klappen und Transport

Den Haken der Kette aushängen, dann Rahmen B um die beiden Bolzen in die Öffnung von Rahmen A drehen. Es wird nichts gelöst; Werkzeug braucht nur der Aufbau der Rahmen selbst. Die beiden Rahmen liegen ineinander, das Paket ist etwa 40 mm dick.

= Wenn etwas klemmt

#table(
  columns: (1fr, 1.4fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Beobachtung*], [*Ursache und Abhilfe*]),
  [Der Ständer kippelt], [Fußanschrägung sitzt schief oder auf der falschen Kante; nachschleifen, bis die vier Füße satt aufliegen. Kleine Unebenheiten mit Filzgleitern ausgleichen],
  [Die Rahmen drehen schwer], [Stoppmuttern zu fest; lösen, einstellen, wieder kontern. Prüfen, ob die Kunststoffscheibe im Spalt liegt und nicht zwischen Scheibe und Stiel klemmt],
  [Beim Klappen wandert der Spalt], [Löcher stehen nicht parallel; wenn es mehr als einen Millimeter ist, auf 9 mm aufbohren],
  [Der Rahmen ist verzogen], [Diagonale messen; ein Stoß mit Domino richtet sich nicht selbst. Nur über die Zwingen beim Leimen zu korrigieren – danach ist es zu spät],
  [Das Brett wackelt auf den Auflagen], [Auflagen nicht parallel oder ein Rahmen verzogen; Filzgleiter gleichen nur kleine Unterschiede aus],
  [Die Kette hält nicht], [Haken in ein zu weit außen liegendes Glied eingehängt; ein Glied weiter einhängen und die Öffnung prüfen],
)

= Anhang

== Maße auf einen Blick

#table(
  columns: (auto, 1fr),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header([*Größe*], [*Wert*]),
  [Stellmaß (B × T × H)], [900 × 416 × 693 mm],
  [Rahmen A außen], [900 × 800 mm],
  [Rahmen B außen], [810 × 710 mm],
  [Alle Bauteile], [43 × 19 mm],
  [Kreuzungshöhe], [325 mm über dem Boden],
  [Abstand der Auflagen], [374 mm],
  [Neigung je Rahmen], [30°, Öffnungswinkel 60°],
  [Neigung der Auflage], [etwa 12°, vorn tiefer],
  [Auflagefläche je Traverse], [19 mm breit, 900 bzw. 810 mm lang],
  [Füße], [die unteren Stielenden, 30° angeschrägt, 43 × 22 mm Auflage],
  [Standfläche], [rund 400 mm tief, vier Füße],
  [Kanten], [R3, an der Kreuzung und den Fugen scharf],
)

== Quellen

- Holz: Regalstollen Buche 2500 × 43 × 19 mm, Bauhaus, 5,60 € je Stück – `docs/regalstollen-bauhaus.md`
- Beschläge mit Produktlinks und Bestand je Markt – `docs/beschlaege-bauhaus.md`
- Modell und Ansichten – `hackbrettstaender.bup`, `docs/iso.png`, `docs/seite.png`, `docs/front.png`
- Aufbau von Null – `build.bup.jsonl`, danach `tools/add_dominoes.py` für die acht Dominos
