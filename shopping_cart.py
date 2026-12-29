
foods = []
price = []
amounts = []
total = 0

while True:
    food = input("What food would you like (q to quit)? ")
    foods.append(food)
    if food.lower() == "q":
        foods.remove("q")
        break
    else:
        prices= float(input("How much would that be per item? $"))
        price.append(prices)
        amount = int(input(f"How many {food} do you want to purchase? "))
        amounts.append(amount)
        print("")

print()
print("------- Your shopping cart -------")

for food in foods:
    print(food)
    total = total + (prices * amount)
print(f"Your total is ${total}")
