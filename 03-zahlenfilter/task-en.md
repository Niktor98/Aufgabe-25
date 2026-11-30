# Process a list of numbers

`number_filter.py` already contains the list `numbers`. Add three functions below it.

1. `sum_numbers(numbers)` receives a list. Start the total at `0`, add each number in a `for` loop, and return the total after the loop.
2. `is_below_limit(number, limit)` receives a number and a limit. Return `True` if the number is less than the limit. In all other cases, the result is `False`. Try the function with `3` and `5`, then with `5` and `5`.
3. `filter_below(numbers, limit)` receives a list and a limit. Create an empty result list inside the function. Loop through the numbers and call `is_below_limit()` for each number. Use `append()` to add matching numbers to the result list, then return it after the loop.

Call the functions below the definitions and print their return values there. Run the filter with a limit of `5` first, then with a limit of `2`. Pass the provided list to both calls.

## Example output

```text
29
True
False
[3, 2, 3]
[]
```
