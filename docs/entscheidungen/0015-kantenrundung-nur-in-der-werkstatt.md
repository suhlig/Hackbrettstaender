# Entscheidung 0015: Kantenrundung R3 nur in der Werkstatt, nicht im Modell

- **Status:** Angenommen; die Ausnahme an den Stoßfugen ist durch [Entscheidung 0028](0028-stossfugen-mitrunden.md) abgelöst

## Kontext

Die Bretter sollen nach dem Verleimen mit R3 gerundet werden, an Stoßfugen und Kreuzung aber scharf bleiben. BenchUp wertet an einem Brett mit Domino-Tasche keine Fräserprofile mehr aus und meldet es als nicht geschlossenen Körper.

## Entscheidung

Die Kantenrundung R3 ist **nicht** im Modell. Sobald eine Domino-Tasche im Brett sitzt, wertet BenchUp an diesem Brett keine Fräserprofile mehr aus und meldet es als nicht geschlossenen Körper. Das Modell zeigt die Bretter deshalb mit scharfen Kanten.

R3 wird nach dem Verleimen in der Werkstatt gefräst und steht in der Bauanleitung. 12 mm beiderseits jeder Fuge und 60 mm um die Kreuzung bleiben scharf (abkleben). An der Kreuzung und an den Stoßfugen bleibt es scharf. Die Ausnahme an den Stoßfugen ist durch [Entscheidung 0028](0028-stossfugen-mitrunden.md) abgelöst; es bleiben nur die 60 mm um die Kreuzung und die Gehrungsflächen der Füße scharf.

Die Rahmenzeichnungen markieren die Abklebzone an der Kreuzung rot. Die separate Abbildung der Kantenrundung ist aus der Bauanleitung entfernt; die Abklebanleitung steht dort als Hinweis im Text.

Implizit ist entschieden, die echten Domino-Verbindungen im Modell wichtiger zu nehmen als die gerundeten Kanten, die Modellabweichung sichtbar zu dokumentieren und die Rundung mit einer Abklebanleitung in die Werkstatt zu tragen.

## Konsequenzen

Das Modell ist an den Kanten nicht maßgleich zum fertigen Ständer. Die Werkstatt braucht die Bauanleitung und die Abklebzonen. Wenn BenchUp Domino-Taschen und Fräserprofile später gemeinsam unterstützt, kann die Rundung ins Modell wandern; bis dahin bleibt die separate Darstellung.

## Quelle

`README.md`: „Maße“, „Annahmen und offene Punkte“, „Dateien“.

## Referenzen

- BenchUp [#38: Router profiles fail on a board with a domino/biscuit pocket: “Each body must be a closed solid”](https://github.com/zerobuck3d/benchup/issues/38) — die Einschränkung, weshalb R3 nur in der Werkstatt ausgeführt wird.
