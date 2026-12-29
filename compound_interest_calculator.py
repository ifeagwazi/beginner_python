principle = 0
rate = 0
time = 0

while principle <= 0:
    principle = float(input("Please enter your principle: "))
    if principle <= 0:
        print("Please enter an actual value")

while rate <= 0:
    rate = float(input("Please enter the interest rate: "))
    if rate <= 0:
        print("Please enter an actual value")

while time <= 0:
    time = int(input("Please enter the amount of years you plan on working with: "))
    if time <= 0:
        print("Please enter an actual value")

amount = principle * ((1 + (rate / 100)) ** time)
print(f"After allowing a principle of ${principle:,} accumulate over {time} year(s) at a rate of {rate}%, the amount obtained is ${amount:,.2f}")