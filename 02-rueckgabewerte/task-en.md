# Reuse return values

Create `labels.py` and write two functions to make a parcel label.

1. `total_weight(unit_weight, quantity)` receives the weight of one item in grams and the number of items. Use them to calculate the total weight and send it back with `return`.
2. `make_label(name, grams)` receives the name of the contents and the total weight. Use an f-string to build the label and send the text back with `return`.
3. Call `total_weight()` with `120` and `3`, and save the returned weight. Then pass `"Screws"` and that weight to `make_label()`. Save the returned text and display it with `print()` outside the functions.

## Example output

```text
Screws: 360 g
```
