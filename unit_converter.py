dimension = input("Do you wish to convert weight (A), height (B), or temperature(C): ")
if dimension.lower() == "a":
    weight = input("Please enter your weight: ")
    unit = input("Kilograms to pounds (A) or Pounds to kilograms(B): ")
    if unit.lower() == "a":
        f_weight = round(int(weight) * 2.205, 2)
        print(f"Your weight in pounds is {f_weight}lbs")
    elif unit.lower() == "b":
        f_weight = round(int(weight) * 0.454, 2)
        print(f"Your weight in kilograms is {f_weight}kg")
    else:
        print("Invalid choice!")

elif dimension.lower() == "b":
    height = input("Please enter your height: ")
    unit_two = input("Centimeters to inches (A) or Inches to centimeters(B): ")
    if unit_two.lower() == "a":
        f_height = round(int(height) / 2.54, 2)
        print(f"Your height in inches is {f_height}in")
    elif unit_two.lower() == "b":
        f_height = round(int(height) * 2.54, 2)
        print(f"Your height in centimeters is {f_height}cm")
    else:
        print("Invalid choice!")

elif dimension.lower() == "c":
    temp = float(input("Enter your temperature: "))
    unit = input("Celsius to Fahrenheit (A) or Fahrenheit to Celsius(B): ")
    unit = unit.lower()

    if unit == "a":
        temp = round((9 * temp) / 5 + 32, 1)
        print(f"The temperature in Fahrenheit is {temp}F")
    elif unit == "b":
        temp = round((temp - 32) * 5 / 9, 1)
        print(f"The temperature in Celsius is {temp}C")
    else:
        print(f"{unit} is an invalid unit")