# Create and update a dictionary

A dictionary stores values under named keys. In the example, `tool["name"]` gives you the value `"Hammer"`. Assigning a value to an existing key updates it. Assigning a value to a new key adds an entry.

```python
tool = {"name": "Hammer", "quantity": 2}
print(tool["name"])
tool["quantity"] = 3
tool["location"] = "Shelf A"
```

Create `plant.py` and apply the pattern to a plant.

1. Create the dictionary `plant` with `name` and `moisture`. Store `"Basil"` and the moisture reading `28`.
2. Read both values using their keys and print them on one line.
3. Add the key `limit` with the value `35`. Then change the existing moisture reading to `38`.
4. Read the three values from the dictionary and print them together.

## Example output

```text
Basil: 28
Basil: 38 (limit: 35)
```
