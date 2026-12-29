import secrets
import string

while True:
    answer = input("How long should the password be?: ")
    if answer.isdigit() and int(answer) >= 6:
        length = int(answer)
        break
    print("Enter a number, 6 or more.")

numbers = input("Include numbers? (y/n): ").lower().startswith("y")
symbols = input("Include symbols? (y/n): ").lower().startswith("y")

pool = string.ascii_letters
if numbers:
    pool += string.digits
if symbols:
    pool += string.punctuation

while True:
    password = ""
    while len(password) < length:
        password += secrets.choice(pool)

    if numbers and not any(c.isdigit() for c in password):
        continue
    if symbols and not any(c in string.punctuation for c in password):
        continue
    break

print(password)