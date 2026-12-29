import random

range = input("Pick a range between 1 and 5, 10, 20, 50, or 100: ")
if range == "100":
    secret_number = random.randint(1, 100)
    guess_count = 0
    while guess_count < 5:
        guess_count += 1
        guess = int(input("Enter your guess: "))
        if guess != secret_number and guess_count == 5:
                print("You've failed!")
                print(F"The correct guess was {secret_number}")
        elif  guess < secret_number and guess_count != 5:
            print("Higher!")
        elif guess > secret_number and guess_count != 5:
            print("Lower!")
        if guess == secret_number:
            print("Correct!")
            break
if range == "50":
    secret_number = random.randint(1, 50)
    guess_count = 0
    while guess_count < 5:
        guess_count += 1
        guess = int(input("Enter your guess: "))
        if guess != secret_number and guess_count == 5:
                print("You've failed!")
                print(F"The correct guess was {secret_number}")
        elif  guess < secret_number and guess_count != 5:
            print("Higher!")
        elif guess > secret_number and guess_count != 5:
                print("Lower!")
        if guess == secret_number:
            print("Correct!")
            break
if range == "20":
    secret_number = random.randint(1, 20)
    guess_count = 0
    while guess_count < 5:
        guess_count += 1
        guess = int(input("Enter your guess: "))
        if guess != secret_number and guess_count == 5:
                print("You've failed!")
                print(F"The correct guess was {secret_number}")
        elif  guess < secret_number and guess_count != 5:
            print("Higher!")
        elif guess > secret_number and guess_count != 5:
                print("Lower!")
        elif guess == secret_number:
            print("Correct!")
            break
if range == "10":
    secret_number = random.randint(1, 10)
    guess_count = 0
    while guess_count < 3:
        guess_count += 1
        guess = int(input("Enter your guess: "))
        if guess != secret_number and guess_count == 5:
                print("You've failed!")
                print(F"The correct guess was {secret_number}")
        elif  guess < secret_number and guess_count != 5:
            print("Higher!")
        elif guess > secret_number and guess_count != 5:
            print("Lower!")
        if guess == secret_number:
            print("Correct!")
            break
if range == "5":
    secret_number = random.randint(1, 5)
    guess_count = 0
    while guess_count < 2:
        guess_count += 1
        guess = int(input("Enter your guess: "))
        if guess != secret_number and guess_count == 2:
                print("You've failed!")
                print(F"The correct guess was {secret_number}")
        elif  guess < secret_number and guess_count != 2:
            print("Higher!")
        elif guess > secret_number and guess_count != 2:
            print("Lower!")
        if guess == secret_number:
            print("Correct!")
            break
