print("---- CONTACT BOOK ----")
print("1. Add contact")
print("2. View contacts")
print("3. Search contact")
print("4. Edit contact")
print("5. Delete contact")
print("6. Quit")

contacts = []

while True:
    print()
    choice = int(input("Choose an option: "))

    if choice == 1:
        while True:
            print()
            contact = input("Contact (q to quit): ")
            if contact.lower() == "q":
                break
            number = int(input("Phone Number: "))
            email = input("Email: ")
            contacts.append({"name": contact, "number": number, "email": email})
    if choice == 2:
        print()
        print("------- CONTACT LIST -------")
        for number, person in enumerate(contacts, start=1):
            print(f"{number}. {person['name']} - {person['number']} - {person['email']}")
    if choice == 3:
        search = input("Search: ")
        found = False
        for position, contact in enumerate(contacts, start=1):
            if search in contact["name"].lower():
                print(f"{contact["name"]} - (0){contact["number"]} ")
                found = True
        if not found:
            print("Not in contacts.")
    if choice == 4:
        edit = int(input("Who would you like to edit: "))
        print(f"Old contact - {contacts[edit - 1]['name']}")
        contacts[edit - 1]['name'] = input("New contact - ")
        print()
        print("------- CONTACT LIST -------")

        for number, person in enumerate(contacts, start=1):
            print(f"{number}. {person['name']} - {person['number']} - {person['email']}")
    if choice == 5:
        delete = int(input("What contact would you like to delete: "))
        contacts.pop(delete - 1)['name']
        print()
        print("------- CONTACT LIST -------")
        for number, person in enumerate(contacts, start=1):
            print(f"{number}. {person['name']} - {person['number']} - {person['email']}")
    if choice == 6:
        print()
        print("---------------------------------------------------------------------")
        break
    else:
        print("Pick a number 1 through 6 according to the list above.")




