import datetime


print("--- EXPENSE TRACKER ---")
print("1. Add expense")
print("2. View expenses")
print("3. See total")
print("4. Delete expense")
print("5. Quit")

expenses = []
prices = []

while True:
    print()
    choice = int(input("Choose an option: "))

    if choice == 1:
        while True:
            expense = input("What did you purchase? (q to quit): ")
            if expense.lower() == "q":
                break
            price = int(input("How much did it cost?: "))
            expenses.append(expense)
            prices.append(price)
    if choice == 2:
        print()
        time = datetime.datetime.now()
        print("Time- " + time.strftime("%I:%M %p"))
        print("------YOUR EXPENSES------")
        for number, expense in enumerate(expenses, start=1):
            print(f"{number}. {expense}")
    if choice == 3:
        total = sum(prices)
        print(f"Your total expenses for today is ${total}.")
    if choice == 4:
        remove = int(input("What do you want to delete? "))
        expenses.pop(remove - 1)
        prices.pop(remove - 1)
        print(f"Removed {remove}")
    if choice == 5:
        print("--------------------------")
        break




