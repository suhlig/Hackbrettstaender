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
  [Stellmaß], [900 × 416 × 702 mm],
  [Rahmen A / B], [900 × 800 mm / 810 × 710 mm],
  [Querschnitt], [43 × 19 mm, alles aus Regalstollen],
  [Kreuzung], [335 mm über dem Boden, 2 × Gewindestange M8],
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
- Kreissäge mit Winkelanschlag
- Oberfräse mit Rundungsfräser *R3*, Nutfräser 12 oder 19 mm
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
  [Traverse A, oben und unten], [900 mm], [43 × 19 mm], [2],
  [Stiel A, links und rechts], [714 mm], [43 × 19 mm], [2],
  [Traverse B, oben und unten], [810 mm], [43 × 19 mm], [2],
  [Stiel B, links und rechts], [624 mm], [43 × 19 mm], [2],
)

Die Traversen bestimmen die Rahmengröße; die Stiele sitzen zwischen ihnen und sind um die beiden Traversenstärken kürzer: 800 − 86 = 714 und 710 − 86 = 624 mm. Rahmen A ist der hohe, hintere, Rahmen B der flachere, vordere.

Aufteilung auf drei Stollen, jeweils erst ein Ende putzen:

- Stollen 1: 900 + 810 + 624 = 2334 mm
- Stollen 2: 900 + 714 + 624 = 2238 mm
- Stollen 3: 714 + 810 = 1524 mm

Die Schnittenden müssen winklig sein, weil die Stiele satt zwischen die Traversen stoßen. Teile beschriften: A oder B, oben oder unten.

= Ecken: Dominos

Jede der acht Ecken ist ein stumpfer Stoß mit einem Domino 6 × 40 mm, je 20 mm in beiden Teilen. Der Domino steht in der Rahmenebene, also in Längsrichtung des Stiels.

- In der *19-mm-Dicke* liegt er mittig: 9,5 mm von jeder Fläche, 6,5 mm Fleisch je Seite.
- In der *43-mm-Breite* liegt er mittig: Mittellinie 21,5 mm von jeder Kante, der 20 mm breite Schlitz beginnt 11,5 mm von der Kante.
- In der *Traverse* liegt die Schlitzmitte ebenfalls 21,5 mm vom Traversenende, weil die Außenkante des Stiels bündig mit diesem Ende liegt.

+ An jedem Stiel die Mittellinie auf die Stirnfläche anreißen, an jeder Traverse 21,5 mm vom Ende auf die Fläche, an die der Stiel stößt.
+ DF 500 mit 6-mm-Fräser, Tiefe 20 mm, Anschlag auf 9,5 mm, Queranschlag auf die angerissene Linie.
+ Je Ecke einen der beiden Schlitze auf „breit“ fräsen, damit die Ecke ohne Zwang zusammenrutscht.
+ Alle acht Ecken trocken stecken und prüfen: Die Rahmen müssen sich ohne Nachdruck schließen, die Außenkanten bündig stehen.

= Probelauf

Jeden Rahmen trocken stecken, mit einer Zwinge zusammenhalten und um 30° kippen – ein Reststück als Lehre unterlegen reicht. In dieser Lage liegt die untere Traverse nur auf einer Längskante auf. Es ist die Kante zwischen Unterseite und Außenfläche, die vom anderen Rahmen wegzeigt, also die Außenseite des Ständers. Diese Kante an beiden unteren Traversen markieren.

Am liegenden Rahmen die Diagonalen messen, denn ein Stoß mit Domino richtet sich nicht von selbst aus: Rahmen A 1204 mm, Rahmen B 1077 mm. Weicht eine Diagonale ab, sitzt ein Domino nicht mittig – lieber jetzt nacharbeiten als nach dem Leimen.

= Füße: anschrägen und ausklinken

Zwei Arbeitsschritte gehören zusammen. Ein 900 mm langes Lineal steht auf keinem realen Boden über die ganze Länge satt; deshalb bekommt jede untere Traverse zwei Füße statt einer durchgehenden Schneide.

== Anschrägen

Weil der Rahmen 30° geneigt steht, liegt die 19 mm breite Unterseite sonst nur auf einer Kante auf. Diese Kante wird abgeschrägt, bis eine waagerechte Auflage entsteht:

- Abgeschrägt wird die Kante zwischen der 19 mm breiten Unterseite und der 43-mm-Außenfläche, also die Kante, die im Ständer unten liegt.
- Die neue Fläche steht 30° zur Unterseite. Sie frisst etwa 16,5 mm der Unterseite und etwa 9,5 mm der Außenfläche; die Auflage wird 19 mm breit, die Traverse bleibt an dieser Seite 33 mm hoch.
- Der Ständer steht danach etwa 8 mm tiefer als im Modell.

Kreissäge: Blatt auf 30° kippen, Traverse flach auf die innere 43-mm-Fläche legen, an der markierten Kante entlang. Ohne Schwenkblatt den Keil an beiden Enden anreißen (16,5 mm auf der Unterseite, 9,5 mm auf der Außenfläche) und mit dem Handhobel nacharbeiten.

== Ausklinken

In die neue Auflage kommt in der Mitte eine Aussparung, sodass links und rechts ein Fuß stehen bleibt:

- 400 mm lang, mittig; damit bleiben bei Rahmen A zwei Füße à 250 mm, bei Rahmen B zwei à 205 mm.
- 4–5 mm tief, über die volle 19-mm-Breite.
- Die Traverse auf zwei 30°-Keile legen, sodass die Auflage waagerecht nach oben zeigt (eine 43-mm-Kante liegt 21,5 mm hoch). Dann mit dem Nutfräser über die mittleren 400 mm fahren, beidseitig durch Zwingen oder Anschläge begrenzt. Auf der stationären Fräse dieselben Keile auf einen Schlitten schrauben.
- Kontrolle: Der Ständer steht auf vier Füßen; ein Lineal quer über die Mitte muss Luft haben.

#hinweis[
  Warum das mehr bringt als eine durchgehende Auflage: Unebenheiten im Boden liegen fast immer irgendwo unter der langen Kante und heben den ganzen Rahmen an. Mit zwei kurzen Füßen je Seite steht der Ständer wie ein Stuhl auf vier definierten Punkten; ein Restkippeln gleichen vier Filzgleiter aus.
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
  [Die Auflage der Füße (die angeschrägte 19-mm-Fläche)], [scharf lassen, darauf steht der Ständer],
)

#figure(
  image("seite.png", width: 58%),
  caption: [Der Ständer von der Seite: Kreuzung bei 335 mm, Auflagen 374 mm auseinander.],
)

Warum die Ausnahme an der Kreuzung: Die Kunststoffscheibe ist 17 mm groß, die Flächen im Spalt sind 19 mm breit, und weil die Stiele im 60°-Winkel zusammentreffen, muss die Scheibe in die Schnittfläche zweier 19-mm-Bänder passen. Da bleibt 1 mm Luft je Seite. Eine 3-mm-Rundung nimmt 6 mm weg; die Scheibe läge dann auf der Wölbung statt auf der Fläche und würde beim Klappen als Keil wirken.

Die Rundung vor dem Verleimen zu fräsen hat einen Grund: Nach dem Zusammenbau kommt der Fräser nicht mehr in die Innenwinkel der Rahmen.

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

Beide Rahmen wie später im Gebrauch zusammenstellen: Rahmen B mittig in A, Auflagen *374 mm* auseinander. Winkel und Kreuzungshöhe ergeben sich daraus von selbst; zur Kontrolle liegt die Kreuzung 327 mm über der Bank – im Modell sind es 335 mm, die Fußanschrägung nimmt 8 mm weg.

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

+ Je eine Ösenschraube in die Mitte der Außenfläche der beiden unteren Traversen, etwa 25 mm über der Auflage.
+ Die Kette an einer Öse dauerhaft befestigen; am anderen Ende durch die Öse führen und den Haken in ein Glied einhängen. Welches Glied, bestimmt die Öffnung; der Rest der Kette hängt lose.
+ Zum Klappen den Haken aushängen – die Rahmen lassen sich dann ineinanderlegen.

#table(
  columns: (auto, auto, auto, auto, auto),
  inset: (x: 6pt, y: 3pt),
  stroke: 0.4pt + luma(180),
  table.header(
    [*Öffnung je Rahmen*], [*Kette zwischen den Ösen*], [*Auflagen*], [*Höhe hinten*], [*Brettneigung*],
  ),
  [25°], [340 mm], [316 mm], [731 mm], [14,5°],
  [27,5°], [368 mm], [345 mm], [715 mm], [13,0°],
  [30°], [397 mm], [374 mm], [698 mm], [11,9°],
  [32,5°], [426 mm], [402 mm], [679 mm], [10,7°],
  [35°], [455 mm], [429 mm], [660 mm], [9,7°],
)

Die Werte sind aus der Modellgeometrie gerechnet; am fertigen Ständer gemessen sind sie ein paar Millimeter anders, und die Höhen liegen durch die Fußanschrägung 8 mm tiefer. Die 30°-Zeile ist die Ausgangsstellung. Mit weiterer Öffnung wird der Ständer flacher und tiefer, mit engerer höher und steiler – enger heißt aber auch: die Füße rücken zusammen, und die Standsicherheit nimmt ab. Unter 25° würde ich nicht gehen.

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
  [Stellmaß (B × T × H)], [900 × 416 × 702 mm],
  [Rahmen A außen], [900 × 800 mm],
  [Rahmen B außen], [810 × 710 mm],
  [Alle Bauteile], [43 × 19 mm],
  [Kreuzungshöhe], [335 mm im Modell, mit Fußanschrägung 327 mm],
  [Abstand der Auflagen], [374 mm],
  [Neigung je Rahmen], [30°, Öffnungswinkel 60°],
  [Neigung der Auflage], [etwa 12°, vorn tiefer],
  [Auflagefläche je Traverse], [19 mm breit, 900 bzw. 810 mm lang],
  [Standfläche], [rund 400 mm tief, vier Füße],
  [Kanten], [R3, an der Kreuzung und den Fugen scharf],
)

== Quellen

- Holz: Regalstollen Buche 2500 × 43 × 19 mm, Bauhaus, 5,60 € je Stück – `docs/regalstollen-bauhaus.md`
- Beschläge mit Produktlinks und Bestand je Markt – `docs/beschlaege-bauhaus.md`
- Modell und Ansichten – `hackbrettstaender.bup`, `docs/iso.png`, `docs/seite.png`, `docs/front.png`
- Aufbau von Null – `build.bup.jsonl`
