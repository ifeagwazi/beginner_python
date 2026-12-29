import random
import time

computer_choice = ("Rock", "Paper", "Scissors")

while True:
    print()
    choice = input("Rock (r), Paper (p), Scissors (s)? ")
    if choice.lower() == "r":
        print()
        print("Your choice: Rock")
        time.sleep(1)
        ccr = random.choice(computer_choice)
        print(f"Computer's Choice: {ccr}")
        if ccr == computer_choice[0]:
            print("We drew!")
        if ccr == computer_choice[1]:
            print("You lost!")
        if ccr == computer_choice[2]:
            print("You won!")
        print("(q to quit)")
        print()
    elif choice.lower() == "p":
        print()
        print("Your choice: Paper")
        time.sleep(1)
        ccr = random.choice(computer_choice)
        print(f"Computer's Choice: {ccr}")
        if ccr == computer_choice[0]:
            print("You won!")
        if ccr == computer_choice[1]:
            print("We drew!")
        if ccr == computer_choice[2]:
            print("You lost!")
        print("(q to quit)")
        print()
    elif choice.lower() == "s":
        print()
        print("Your choice: Scissors")
        time.sleep(1)
        ccr = random.choice(computer_choice)
        print(f"Computer's Choice: {ccr}")
        if ccr == computer_choice[0]:
            print("You lost!")
        if ccr == computer_choice[1]:
            print("You won!")
        if ccr == computer_choice[2]:
            print("We drew!")
        print("(q to quit)")
        print()
    elif choice.lower() == "q":
        break
    else:
        print("Make sure to type r for Rock, p for Paper, s for Scissors, or q to quit the game")
        print()