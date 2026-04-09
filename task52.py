tasks = []

while True:
    print("\n--- To-Do List ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added ✅")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks 📭")
        else:
            print("Your tasks:")
            for i in range(len(tasks)):
                print(i+1, "-", tasks[i])

    elif choice == "3":
        num = int(input("Enter task number to remove: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num-1)
            print(removed, "removed ❌")
        else:
            print("Invalid number")

    elif choice == "4":
        print("Goodbye 👋")
        break

    else:
        print("Invalid choice ❌")
        