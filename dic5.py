
delivery_1 = {"pen": 12, "book": 5, "bag": 2}
delivery_2 = {"book": 4, "ruler": 10, "pen": 3}

combined = {}

for item, quantity in delivery_1.items():
    combined[item] = quantity

for item, quantity in delivery_2.items():
    if item in combined:
        combined[item] += quantity
    else:
        combined[item] = quantity

grand_total = sum(combined.values())

print("Combined delivery:", combined)
print("Grand total:", grand_total)
