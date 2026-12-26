names = []
phones = []

while True:
    print("\n1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Enter name: ")
        phone = input("Enter phone: ")

        names.append(name)
        phones.append(phone)

    elif choice == 2:
        name = input("Search name: ")

        if name in names:
            i = names.index(name)
            print(names[i], phones[i])
        else:
            print("Contact not found")

    elif choice == 3:
        name = input("Enter name: ")

        if name in names:
            i = names.index(name)
            phones[i] = input("New phone: ")

    elif choice == 4:
        name = input("Enter name: ")

        if name in names:
            i = names.index(name)
            names.pop(i)
            phones.pop(i)

    elif choice == 5:
        break