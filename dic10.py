
sales = [
    {"product": "Pen", "quantity": 3, "price": 15},
    {"product": "Book", "quantity": 2, "price": 120},
    {"product": "Pen", "quantity": 5, "price": 15},
    {"product": "Bag", "quantity": 1, "price": 850},
    {"product": "Book", "quantity": -1, "price": 120},
    {"product": "Ruler", "quantity": 4, "price": 20}
]

revenue = {}
high_revenue = []

total_revenue = 0
invalid_count = 0

for sale in sales:

    product = sale["product"]
    quantity = sale["quantity"]
    price = sale["price"]

    # Ignore invalid records
    if quantity <= 0 or price < 0:
        invalid_count += 1
        continue

    # Calculate transaction revenue
    amount = quantity * price

    # Add revenue by product
    revenue[product] = revenue.get(product, 0) + amount

    # Calculate total revenue
    total_revenue += amount

    # Store transactions with revenue >= 200
    if amount >= 200:
        high_revenue.append({
            "product": product,
            "revenue": amount
        })

# Find product with highest revenue
highest_product = max(revenue, key=revenue.get)

print("Revenue by product:", revenue)
print("Total revenue: Tk", total_revenue)
print("Highest revenue product:", highest_product)
print("High revenue transactions:", high_revenue)
print("Invalid records:", invalid_count)
