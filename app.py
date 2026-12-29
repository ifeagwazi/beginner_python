# Variables - a variable behaves as if it was the value contained, having unique names.
#             a variable can be assigned with the help of the '=' character.

#    1.) strings - series of text (words or numbers), always in "", '', or ''' '''
#    2.) booleans - 'True or False'
#    3.) integers - whole numbers; can undergo arithmetic operations like addition (+),
#                   subtraction (-), multiplication (*), and division (/).
#    4.) floats - integers containing decimal points

# For example:
# strings
first_name = "Emmanuel"
food = "my chioma🩷"
email = "ifeagwazi08@gmail.com"

# In this example, 'first_name' is the variable, and it is assigned to the string "Emmanuel"
# with the help of the '='.

# The function 'print()' helps write out lines of code. For example:

# print(first_name)

# This writes out the string assigned to the variable 'first_name' when we run our code.

# An f-string is the easiest way to display a variable. To use formatted string literals, begin
# a string with F or f before the opening quotation mark or triple quotation mark. Inside this
# string, you can write a Python expression between { and } characters that can refer to
# variables or literal values. For example:

# print(f"Hello, {first_name}")
# print(f"My favorite food is {food}")
# print(f"My email address is: {email}")

# integers
age = 17
quantity = 3
students = 17
# print(f"Your class has {students} students present")
# print(f"You are buying {quantity} items")
# print(f"I am {age} years old.")

# floats
price = 10.99
# print(f"The price is ${price}")
gpa = 3.2
# print(f"Your GPA is {gpa}")
distance = 5.5
# print(f"You ran {distance} miles!")

# booleans
is_student = True
# print(F"Are you a student? {is_student}")
for_sale = False
# print(f"Is this for sale? {for_sale}")

# Assignment
# string
middle_name = "Chiagoziem"
# integers
years_left = 4
# float
root_two = 0.7071
# boolean
is_adult = False

# -----------------------------------------------------------------------------------------------

# Typecasting - The process of converting a variable from one data type to another
#               str(), int(), float(), bool()

name = "Ifeagwazi Emmanuel"
# age = 17
# gpa = 4.6
# is_student = True

# To get the data type of a variable, the function, 'type()' is used. For example:

# print(type(gpa))

# When ran, the result is "<class 'float'>"
# Using the typecast functions str(), int(), float(), bool(), we can convert variables from
# one data type to another

conv_gpa = int(gpa)
# print(conv_gpa)

conv_age = float(age)
# print(conv_age)

# Because integers are strictly whole numbers, when a float is converted to an integer, it
# loses its decimal point and becomes a whole number, usually rounded down. Vice versa, when
# an integer is converted to a float, it gains a decimal  point at its end.
# "age += 1" == "age + 1 = "

# -------------------------------------------------------------------------------------------------

# input() - This is a function that prompts the user to enter their data and returns the
#           entered data as a string

# name = input("What is your name: ")
# age = input("How old are you?: ")

age = int(age) + 1

# print(f"Hello, {name}!")
# print("Happy Birthday!")
# print(f"You are {age} years old!")

# Exercise 1: Calculating the area of a rectangle
# length = float(input("What is the length of your rectangle: "))
# width = float(input("What is the width of your rectangle: "))

# area = length * width
# print(f"The area of your rectangle is {area}cm²")

# Exercise 2: Shopping Cart Program
# item = input("What item would you like to buy: ")
# price = float(input("What's the price?: "))
# quantity = int(input("How many items would you like?: "))
# total = price * quantity
# print(F"You have bought {quantity} items.")
# print(f"Your total is ${total}")

# --------------------------------------------------------------------------------------------------

# Arithmetic Operations
# Exponents (**)

friends = 2
friends **= 2
# print(friends)

# Modulus (%) - gives the remainder after division

friends = 10
rmder = friends % 3
# print(rmder)

# ---------------------------------------------------------------------------------------------------------

# Math Functions
# Rounding Up & Down/Estimation/Approximation

x = 4.75
est = round(x)
# print(est)

# Absolute - finds the distance of a number from 0 as a whole number
y = -3
absolute = abs(y)
# print(absolute)

# Power/Indices

z = 4
ind = pow(z, 2)
# print(ind)

# Maximum Number - finds the number with the highest value in a set of numbers

high = max(x, y, z)
# print(high)

# Minimum Number - finds the number with the lowest value in a set of numbers

low = min(x, y, z)
# print(min)

# ---------------------------------------------------------------------------------------------------

# Constants - to access mathematical constants, we type 'import math' at the top of our
#            editor

import math

# The value of pi

# print(math.pi)

# The value of e

# print(math.e)

# Square Roots

result = math.sqrt(z)
# print(result)

# math.ceil() - always rounds up the number in the brackets

w = 4.4
# result = math.ceil(w)
# print(result)

# math.floor() - always rounds down the number in the brackets

# w = 5.8
# result = math.floor(w)
# print(result)

# Exercise 3 - Calculating the circumference of a circle

# radius = float(input("What is the radius of your circle? "))
# circumference = round(2 * math.pi * radius, 2)
# print(f"The circumference of your circle is {circumference}cm")

# Exercise 4 - Calculating the area of a circle

# radius = float(input("What is the radius of your circle? "))
# area = round(math.pi * (radius ** 2), 2)
# print(f"The area of the circle is {area}cm²")

# Exercise 5  Calculating the hypotenuse of a triangle

# h1 = float(input("What is the length of the height of your triangle: "))
# b = float(input("What is the length of the base of your triangle: "))
# hypotenuse = round(math.sqrt(pow(h1, 2) + pow(b, 2)), 2)
# print(f"The hypotenuse of your triangle is {hypotenuse}cm")

# -----------------------------------------------------------------------------------------------------

# If Statements
# if - execute code only if conditions are met (True)
# else - do something else
# elif - to check for multiple conditions

# age = int(input("Enter your age: "))

# if age >= 18 and age <= 65:
#    print("You are now signed up!")
# elif age < 0:
#    print("You haven't been born yet!")
# elif age > 80:
#    print("You are too old to sign up!")
# else:
#    print("You must be at least 18 years old to sign up!")

# response = input("Would you like to eat (Y/N)? ")
# if response == "Y": # == - this means 'equal to' or 'is equal to'
#    print("Have some food!")
# else:
#    print("Alright, have fun then!")

# name = input("What is your name?")
# if name == "":
#    print("You didn't enter a name!")
# else:
#    print(f"Hello, {name}!")

# for_sale = True
# if for_sale:
#    print("Your desired item is for sale!")
# else:
#    print("Your desired item is not for sale!")

# online = True
# if online:
#    print("User is online")
# else:
#    print("User is not online")

# ----------------------------------------------------------------------------------------------------------

# Logical Operators - these are used to evaluate multiple conditions (or, and, not)
#                    and - both conditions must be true
#                    not - inverts the condition (not False, not True)
#                    or - at least one condition must be true

# temp = 25
# is_raining = True

# if temp > 75 or temp < 0 or is_raining:
#    print("The outdoor event is cancelled")
# else:
#    print("The outdoor event is still scheduled")

# temp = 25
# is_sunny = True

# if temp >= 28 and is_sunny:
#    print("It is HOT outside")
#    print("It is SUNNY")
# elif temp <= 0 and is_sunny:
#    print ("It is COLD outside")
#    print("It is SUNNY")
# elif 28 > temp > 0 and is_sunny:
#    print("It is WARM outside")
#    print("It is SUNNY")
# if temp >= 28 and not is_sunny:
#    print("It is HOT outside")
#    print("It is CLOUDY")
# elif temp <= 0 and not is_sunny:
#    print ("It is COLD outside")
#    print("It is SUNNY")
# elif 28 > temp > 0 and not is_sunny:
#    print("It is WARM outside")
#    print("It is SUNNY")

# --------------------------------------------------------------------------------------------------------------

# Conditional Expressions - one-line shortcuts for the if-else statement (ternary operator)
#                           Print or assign one of two value based on a condition
#                           X if condition else Y

num = 5
numm = 6
# result = ("Positive" if num > 0 else "Negative")
# result = ("Even" if num % 2 == 0 else "Odd")
# max_num = (num if num > numm else numm)
# min_num = (num if num < numm else numm)
# status =("Adult" if num >= 18 else "Child")
# print(status)

# -------------------------------------------------------------------------------------------------------------------------

# String Methods

# len() - produces the length of a string (how many characters it has)

# name = input("What is your name? ")
# print(len(name))

# var.find() - returns the first occurrence of a given character

# print(name.find("E"))

# var.rfind() - returns the last occurrence of a given character

# print(name.rfind("e"))

# var.upper() - makes string all caps
# var.capitalise() - capitalises the first letter of a string
# var.lower() - makes string all lower case
# var.isdigit() - returns 'True' if string contains all numbers, 'False' if not
# var.isalpha() - returns 'True' if string contains all alphabets, 'False' if not
# var.count() - calculates the amount of characters that exists in a string

# e = name.count("e")
# print(e)

# var.replace() - replaces characters in a string with another character

# z = name.replace("e", "a")
# print(z)

# ----------------------------------------------------------------------------------------------------------------

# Exercise 6 - Validate User Input
# username = input("Enter your desired username: ")

# if len(username) > 12:
#    print("Your username should not be longer than 12 characters")
# elif username.count(" ") >= 1:
#    print("Your username should not contain spaces")
# elif username.isalpha() == False:
#    print("Your username should not contain any numbers")
# else:
#    print("Amazing username")

# -------------------------------------------------------------------------------------------------------------------

# Indexing - Accessing elements of a sequence using '[]' (indexing operator)
#            [start : end : step]

credit_card = "1234-5678-9012-3456"

# print(credit_card[0]) #this prints the first number in the credit_card variable
# print(credit_card[0:4]) #this prints the first 4 characters, with the ending index being exclusive
# print(credit_card[:4]) #same as print above, python assumes the start index is 0
# print(credit_card[5:]) #here, python assumes you need from starting index 5 till the rest of the
# string
# print(credit_card[-1]) #this is to print the last character in a string
# print(credit_card[::2]) #starting from index 0, it prints every character in two's.
# print(credit_card[::-1]) #this will reverse the string

# To attain the last 4 digits of a credit card number

last_digits = credit_card[-4:]
# print(f"XXXX-XXXX-XXXX-{last_digits}")

credit_card = credit_card[::-1]
# print(credit_card)

# -----------------------------------------------------------------------------------------------------------

# Format specifiers - these format a value based on what flags are inserted {value:flags}

# .(number)f = round to that many decimal places
# :(number) = allocate that many spaces
# :03 = allocate and zero pad that many spaces
# :< = left justify
# :> = right justify
# :^ = center align
# :+ = use a plus sign to indicate positive value
# := = place sign to leftmost position
# : = insert a space before positive numbers
# :, = comma separator


price1 = 3544.14159
price2 = -98743.65
price3 = 1247.34

# print(f"Price 1 is ${price1:.2f}") # two decimal places
# print(f"Price 2 is ${price2:10}")  # character will be given total of 10 spaces
# print(f"Price 3 is ${price3:010}") # zero pads and gives character total of 10 spaces
# print(f"Price 1 is ${price1:<10}") # left align +10 spaces
# print(f"Price 2 is ${price2:>10}") # right align +10 spaces
# print(f"Price 3 is ${price3:^10}") #center align +10 spaces
# print(f"Price 1 is ${price1:,}") # adds a comma separator
# print(f"Price 2 is ${price1:,.2f}") #adds comma separator and two decimal places
# print(f"Price 3 is ${price1:+}") # adds plus sign in-front of positive numbers
# print(f"Price 1 is ${price1: }") #adds plus sign in-front of positive numbers

# -----------------------------------------------------------------------------------------------------------

# While loops - Executes code while a condition remains true

# name = input("Please enter your name: ")

# if name == "":
#    print("You did not enter your name")
# else:
#    print(f"Hello, {name}!")

# ...incorporating while loop

# while name == "":
#    print("You did not enter your name")
#    name = input("Please enter your name: ")
# print(f"Hello, {name}!")

# age = int(input("Please enter your age: "))

# while age < 0:
#    print("Please enter an actual age.")
#    age = int(input("Please enter your age: "))
# print(f"You're {age} years old")

# ------------------------------------------------------------------------------------------------------------------

# for loops - they execute a block of code a fixed number of times, and can iterate (to run a set of
#             instructions or a formula repeatedly) over a range, string, sequence, etc.

# for x in range(1, 11):
#    print(x)             #this is to repeat numbers 1-10 and stop at the eleventh

# for x in reversed(range(1, 11)): #the reversed() function reverses
#    print(x)
# print("HAPPY NEW YEAR!!!")

# for x in range(1, 11, 2): #counts in 2's
#    print(x)

credit_card = "1234-5678-9012-3456"

# for x in credit_card:
#    print(x)

# for x in range(1, 21):
#    if x == 13:
#        continue #this is to skip over, pass over, ignore
#    else:
#        print(x)

# for x in range(1, 21):
#    if x == 13:
#        break #this is to end the loop
#    else:
#        print(x)

# ------------------------------------------------------------------------------------------------------------
# Nested loops - a loop within another loop (outer, inner)
#                 ie. outer loop:
#                        inner loop:

#for x in range(1, 10):
#    print(x, end="") # the 'end=""' function breaks lines

#rows = int(input("Enter number of rows: "))
#cols = int(input("Enter number of columns: "))
#symbols = input("Enter symbol you'd like to use: ")

#for x in range(rows):
#    for y in range(cols):
#       print(symbols, end="")
#    print()

#-------------------------------------------------------------------------------------------------------------

# Collection - a single 'variable' used to store multiple values
#              list[] - ordered and changeable; allow duplicates
#              set{} - unordered and immutable; allows addition and removal; doesn't allow duplicates
#              tuple() - ordered and unchangeable; allows duplicates; faster

fruit = ["apple", "banana", "cherry", "watermelon", "orange"]
#print(fruit[3]) #printing variable[index] prints out the index of an element in a list

fruit[2] = "mango" #changes elements

#for x in fruit:
#    print(x)

#print(len(fruit)) #this prints the total number of elements in a list
#print("cherry" in fruit) #this prints a boolean after checking if an element is in a variable

# var.append() - add elements
# var.remove() - removes elements
# var.insert(element, index) - inserts elements at given index
# var.sort() - sorts alphabetically or in ascending order
# var.reverse() - reverses list
# var.clear() - clears elements
# var.index() - returns the index of the elements
# var.count() - counts the amount of elements

#------------------------------------------------------------------------------------------------------------

# 2D Collections - a 2D list is a list made up of lists

fruit = ["oranges", "pineapple", "watermelon", "grape"]
vegetable = ["carrots", "celery", "onion", "cabbage"]
meat = ["chicken", "mutton", "turkey", "pork"]

groceries = [fruit, vegetable, meat]
#print(groceries[2]) #this prints the list 'fruit'
#print(groceries[0][1]) #this prints the element 'pineapple'

#can also be written as...

#groceries = [
#    ["carrots", "celery", "onion", "cabbage"],
#    ["oranges", "pineapple", "watermelon", "grape"],
#    ["chicken", "mutton", "turkey", "pork"]
#]

# to iterate over every element in 2d lists, use nested loops

#for collection in groceries:
#    for item in collection:
#        print(item)

# Exercise 7 - 2D keypad

row_one = [1, 2, 3]
row_two = [4, 5, 6]
row_three = [7, 8, 9]
row_four = ["*", 0, "#"]
keypad = [row_one, row_two, row_three, row_four]
#for row in keypad:
#    for number in row:
#        print(number, end=" ")
#    print()

#----------------------------------------------------------------------------------------------------------

# Dictionary = A collection of {key:value} pairs
#              ordered and changeable; no duplicates

capitals = {
    "USA":"Washington D.C.",
    "India":"New Delhi",
    "China":"Beijing",
    "Russia":"Moscow"
}

# To get values, use var.get() to get the key

# print(capitals.get("USA"))

# To add new data, used var.update({})

capitals.update({"Nigeria": "Abuja"})

# To remove, var.pop()
# To remove the last, var.popitem()
# To clear dictionary, var.clear()
# To retrieve keys only, var.keys()
# To retrieve values only, var.values()
# var.items() retrieves a "2D list"

#----------------------------------------------------------------------------------------------------------

import random

# random.randint(a, b) - to print a random number; a and b being the range
# random.random() - random float between 0-1

# to choose an option in a list -
# options = ("rock", "paper", "scissors")
# rmzer = random.choice(options)
# print(rmzer)

#cards = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "K", "Q"]
#random.shuffle(cards)
#print(cards)












