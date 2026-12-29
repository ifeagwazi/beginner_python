choice = input("Story A (A) or Story (B): ")
choice = choice.upper()
if choice == "A":
    place = input("A place or type of place: ")
    noun = input("A noun: ")
    adjective = input("An adjective, describing something or someone: ")
    verb = input("A verb, not ending in 'ing' or 'ed': ")
    noun2 = input("A noun, different from before: ")
    verb2 = input("Another verb, not ending in 'ing' or 'ed': ")
    verb3 = input("__ on something: ")
    print("")
    print(f"Yesterday, as i was coming back from the {place}, i ran into some kind of {noun}")
    print(f"The {noun} looked really {adjective} so i decided to {verb}")
    print(f"As i started getting ready to {verb}, I heard a noise behind me.")
    print(f"It was a {noun2}, and I couldn't help but {verb2} and {verb3} on it!")
elif choice == "B":
    rls = input("A human relationship (brother, friend, teacher, doctor):")
    pro = input("He or she? ")
    adjective2 = input("An adjective, describing someone: ")
    if pro == "he":
        himher = "him"
    elif pro == "she":
        himher = "her"
    verb4 = input("A verb, doing something for somebody: ")
    verb5 = input("A verb, doing something to somebody; an action: ")
    print(f"I visited my {rls} yesterday.")
    print(f"{pro.capitalize()} looked {adjective2} so I chose to {verb4} for {himher}")
    print(f"As I did so, she began to look even more {adjective2} so i stopped and decided to {verb5} {himher}.")




