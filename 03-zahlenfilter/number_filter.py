numbers = [7, 3, 5, 2, 3, 9]

def sum_numbers(numbers):
    total = 0

    for number in numbers:
        total += number

    return total


def is_below_limit(number, limit):
    if number < limit:
        return True
    else:
        return False


def filter_below(numbers, limit):
    result = []

    for number in numbers:
        if is_below_limit(number, limit):
            result.append(number)

    return result


print(sum_numbers(numbers))
print(is_below_limit(3, 5))
print(is_below_limit(5, 5))
print(filter_below(numbers, 5))
print(filter_below(numbers, 2))
