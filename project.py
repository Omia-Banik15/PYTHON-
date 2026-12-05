


#  Available products and their prices
prices = {
    "rice": 75,
    "oil": 185,
    "sugar": 120,
    "milk": 95,
    "egg": 12,
    "flour": 65,
    "salt": 40,
    "lentil": 130,
    "potato": 45,
    "onion": 80,
    "tea": 250,
    "coffee": 450,
    "biscuit": 50,
    "soap": 70,
    "shampoo": 180
}

#  Display available products
print("========== AVAILABLE PRODUCTS ==========")

for item, price in prices.items():
    print(f"{item}: Tk {price:.2f}")

#  Create an empty order dictionary
order = {}

#  Ask how many order entries the customer wants
n = int(input("\nHow many order entries? "))

#  Take product names and quantities
for i in range(n):
    item = input(f"Enter product {i+1}: ").lower()
    quantity = int(input("Enter quantity: "))

    # Check product availability
    if item not in prices:
        print(item, "is not available.")

    #  Check whether quantity is positive
    elif quantity <= 0:
        print("Quantity must be positive.")

    else:
        #  Combine repeated products
        order[item] = order.get(item, 0) + quantity

# Display the final combined order
print("\n========== FINAL COMBINED ORDER ==========")
print(order)

#  Create an empty bill dictionary
bill = {}

subtotal = 0

# Calculate each product's total cost
for item, quantity in order.items():

    unit_price = prices[item]
    total = quantity * unit_price

    bill[item] = {
        "quantity": quantity,
        "unit_price": unit_price,
        "total": total
    }

    subtotal = subtotal + total

#  Calculate discount
if subtotal >= 1000:
    discount = subtotal * 0.05
else:
    discount = 0

#  Calculate VAT after discount
vat = (subtotal - discount) * 0.02

#  Calculate final payable amount
final_amount = subtotal - discount + vat

#  Display the itemised bill
print("\n================ GROCERY SHOP BILL ================")
print(f"{'Item':<12}{'Quantity':<12}{'Unit Price':<15}{'Total':<12}")
print("---------------------------------------------------")

for item, details in bill.items():
    print(f"{item:<12}{details['quantity']:<12}"
          f"{details['unit_price']:<15.2f}{details['total']:<12.2f}")

print("---------------------------------------------------")
print(f"Subtotal: Tk {subtotal:.2f}")

if discount > 0:
    print(f"Discount (5%): Tk {discount:.2f}")
else:
    print(f"Discount (0%): Tk {discount:.2f}")

print(f"VAT (2%): Tk {vat:.2f}")
print("---------------------------------------------------")
print(f"Final amount: Tk {final_amount:.2f}")
print("===================================================")

