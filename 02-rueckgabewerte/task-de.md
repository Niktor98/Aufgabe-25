# Rückgabewerte weiterverwenden

Erstellt `labels.py` und schreibt zwei Funktionen für ein Paketetikett.

1. `total_weight(unit_weight, quantity)` erhält das Gewicht eines einzelnen Stücks in Gramm und die Stückzahl. Berechnet damit das Gesamtgewicht und gebt es mit `return` zurück.
2. `make_label(name, grams)` erhält den Namen des Inhalts und das Gesamtgewicht. Erstellt mit einem f-String das Etikett und gebt den Text mit `return` zurück.
3. Ruft `total_weight()` mit `120` und `3` auf und speichert das zurückgegebene Gewicht. Übergebt anschließend `"Screws"` und dieses Gewicht an `make_label()`. Speichert den zurückgegebenen Text und gebt ihn außerhalb der Funktionen mit `print()` aus.

## Beispielausgabe

```text
Screws: 360 g
```
