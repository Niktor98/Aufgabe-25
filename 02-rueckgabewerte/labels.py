def total_weight(unit_weight, quantity):
    return unit_weight * quantity


def make_label(name, grams):
    return f"{name}: {grams} g"


weight = total_weight(120, 3)
label = make_label("Screws", weight)

print(label)
