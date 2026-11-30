# Eine Zahlenliste verarbeiten

In `number_filter.py` steht bereits die Liste `numbers`. Ergänzt darunter drei Funktionen.

1. `sum_numbers(numbers)` erhält eine Liste. Beginnt die Summe bei `0`, addiert in einer `for`-Schleife jede Zahl und gebt die Summe nach der Schleife zurück.
2. `is_below_limit(number, limit)` erhält eine Zahl und ein Limit. Gebt `True` zurück, wenn die Zahl kleiner als das Limit ist. In allen anderen Fällen ist das Ergebnis `False`. Probiert die Funktion mit `3` und `5` sowie mit `5` und `5` aus.
3. `filter_below(numbers, limit)` erhält eine Liste und ein Limit. Legt in der Funktion eine leere Ergebnisliste an. Durchlauft die Zahlen und ruft für jede Zahl `is_below_limit()` auf. Hängt passende Zahlen mit `append()` an die Ergebnisliste an und gebt diese nach der Schleife zurück.

Ruft die Funktionen unterhalb der Definitionen auf und gebt dort ihre Rückgabewerte aus. Verwendet für den Filter zuerst das Limit `5`, dann das Limit `2`. Beide Aufrufe bekommen die vorbereitete Liste.

## Beispielausgabe

```text
29
True
False
[3, 2, 3]
[]
```
