# Einen Pflanzenbericht erstellen

In `plant_report.py` steht die Liste `plants`. Jedes Element ist ein Dictionary mit dem Namen der Pflanze (`name`), ihrer gemessenen Feuchtigkeit (`moisture`) und ihrem Grenzwert (`limit`).

1. Schreibt `needs_water(moisture, limit)`. Die Funktion gibt `True` zurück, wenn der Messwert unter dem Grenzwert liegt. Ab dem Grenzwert gibt sie `False` zurück.
2. Schreibt `print_plant_report(plants)`. Durchlauft die Liste mit `for`. Lest für jede Pflanze die Werte über ihre Schlüssel aus und übergebt Messwert und Grenzwert an `needs_water()`. Gebt den Namen zusammen mit `Water` oder `OK` aus. Zählt bei `Water` mit und gebt die Gesamtzahl nach der Schleife aus.
3. Ruft `print_plant_report(plants)` unterhalb der Funktionsdefinitionen auf.

## Beispielausgabe

```text
Basil: Water
Mint: OK
Rosemary: OK
Parsley: Water
Plants to water: 2
```

## Bonus – Pflanzen mit Gießbedarf filtern

Schreibt `filter_plants_to_water(plants)`. Legt in der Funktion eine neue Liste an und verwendet `needs_water()` für die Auswahl. Hängt jeweils das gesamte passende Dictionary mit `append()` an und gebt die Ergebnisliste zurück. Ruft die Funktion mit den Beispieldaten auf und gebt die zurückgegebene Liste aus. Sie enthält die beiden Dictionaries für `Basil` und `Parsley` in dieser Reihenfolge.
