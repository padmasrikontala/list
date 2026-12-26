tasks = []

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        task = input("Enter task: ")
        tasks.append(task)

    elif choice == 2:
        for i, task in enumerate(tasks):
            print(i + 1, task)

    elif choice == 3:
        task = input("Enter completed task: ")
        if task in tasks:
            tasks.remove(task)
            print("Task completed")

    elif choice == 4:
        task = input("Enter task to delete: ")
        if task in tasks:
            tasks.remove(task)

    elif choice == 5:
        break