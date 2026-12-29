shopping = {
    "Carrots": 1.99,
    "Tomatoes": 1.99,
    "Assorted Fruits": 17.99,
    "Tissues": 5.99,
    "Toothpaste": 4.99,
    "Bottled Water": 1.99,
    "Assorted Greens": 8.99
}

# Unified stock list to match the dictionary keys exactly
stock = ["Carrots", "Tomatoes", "Assorted Fruits", "Tissues", "Toothpaste", "Bottled Water", "Assorted Greens"]
my_cart = []
total = 0

print("----------Stock----------")
for items in stock:
    print(items)
print()

while True:
    my_items = input("What items would you like (q to quit)? ")
    if my_items.lower() == "q":
        break
    item_key = my_items.title()
    if item_key in shopping:
        quantity = int(input(f"How many {my_items.lower()} would you like? "))
        item_price = shopping[item_key]
        total += item_price * quantity
        my_cart.append(f"{item_key} (x{quantity})")
    else:
        print("Sorry, your item is not in stock.")

print()
print("Total Items in Shopping Cart: ")
for items in my_cart:
    print(items)
print(f"\nFinal Receipt Total: ${total:.2f}")
