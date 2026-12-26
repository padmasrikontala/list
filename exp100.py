titles = []
authors = []
availability = []

while True:
    print("\n1. Add Book")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        title = input("Enter book title: ")
        author = input("Enter author: ")

        titles.append(title)
        authors.append(author)
        availability.append("Available")

    elif choice == 2:
        title = input("Enter book title: ")

        if title in titles:
            i = titles.index(title)
            print("Author:", authors[i])
            print("Status:", availability[i])
        else:
            print("Book not found")

    elif choice == 3:
        title = input("Enter book title: ")

        if title in titles:
            i = titles.index(title)

            if availability[i] == "Available":
                availability[i] = "Issued"
                print("Book issued")
            else:
                print("Book already issued")

    elif choice == 4:
        title = input("Enter book title: ")

        if title in titles:
            i = titles.index(title)
            availability[i] = "Available"
            print("Book returned")

    elif choice == 5:
        break