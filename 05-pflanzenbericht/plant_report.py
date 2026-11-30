plants = [
    {"name": "Basil", "moisture": 28, "limit": 35},
    {"name": "Mint", "moisture": 45, "limit": 40},
    {"name": "Rosemary", "moisture": 20, "limit": 20},
    {"name": "Parsley", "moisture": 30, "limit": 40},
]


def needs_water(moisture, limit):
    if moisture < limit:
        return True
    else:
        return False


def print_plant_report(plants):
    count = 0

    for plant in plants:
        if needs_water(plant["moisture"], plant["limit"]):
            print(f"{plant['name']}: Water")
            count += 1
        else:
            print(f"{plant['name']}: OK")

    print(f"Plants to water: {count}")


def filter_plants_to_water(plants):
    result = []

    for plant in plants:
        if needs_water(plant["moisture"], plant["limit"]):
            result.append(plant)

    return result


print_plant_report(plants)
print(filter_plants_to_water(plants))
