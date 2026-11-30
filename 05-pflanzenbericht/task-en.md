# Build a plant report

`plant_report.py` contains the list `plants`. Each item is a dictionary with the plant's name (`name`), its moisture reading (`moisture`), and its limit (`limit`).

1. Write `needs_water(moisture, limit)`. The function returns `True` if the reading is below the limit. At or above the limit, it returns `False`.
2. Write `print_plant_report(plants)`. Loop through the list with `for`. For each plant, read the values using their keys and pass the reading and limit to `needs_water()`. Print the name together with `Water` or `OK`. Count the plants marked `Water` and print the total after the loop.
3. Call `print_plant_report(plants)` below the function definitions.

## Example output

```text
Basil: Water
Mint: OK
Rosemary: OK
Parsley: Water
Plants to water: 2
```

## Bonus – Filter plants that need water

Write `filter_plants_to_water(plants)`. Create a new list inside the function and use `needs_water()` to select plants. Use `append()` to add each matching dictionary in full and return the result list. Call the function with the sample data and print the returned list. It contains the two dictionaries for `Basil` and `Parsley` in that order.
