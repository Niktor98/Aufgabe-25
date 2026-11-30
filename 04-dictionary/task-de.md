# Ein Dictionary erstellen und ändern

Ein Dictionary speichert Werte unter benannten Schlüsseln. Im Beispiel liefert `tool["name"]` den Wert `"Hammer"`. Eine Zuweisung mit einem vorhandenen Schlüssel ändert den Wert. Eine Zuweisung mit einem neuen Schlüssel ergänzt einen Eintrag.

```python
tool = {"name": "Hammer", "quantity": 2}
print(tool["name"])
tool["quantity"] = 3
tool["location"] = "Shelf A"
```

Erstellt `plant.py` und übertragt das Muster auf eine Pflanze.

1. Legt das Dictionary `plant` mit `name` und `moisture` an. Speichert `"Basil"` und den Feuchtigkeitswert `28`.
2. Lest beide Werte über ihre Schlüssel aus und gebt sie in einer Zeile aus.
3. Ergänzt den Schlüssel `limit` mit dem Wert `35`. Ändert danach den vorhandenen Feuchtigkeitswert auf `38`.
4. Lest die drei Werte aus dem Dictionary und gebt sie zusammen aus.

## Beispielausgabe

```text
Basil: 28
Basil: 38 (limit: 35)
```
