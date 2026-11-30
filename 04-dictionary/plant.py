plant = {
    "name": "Basil",
    "moisture": 28
}

print(f"{plant['name']}: {plant['moisture']}")

plant["limit"] = 35
plant["moisture"] = 38

print(f"{plant['name']}: {plant['moisture']} (limit: {plant['limit']})")
