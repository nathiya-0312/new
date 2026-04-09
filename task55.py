students = {}

while True:
    print("\n--- Student Record System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        mark = int(input("Enter marks: "))
        students[name] = mark
        print("Student added ✅")

    elif choice == "2":
        if len(students) == 0:
            print("No records 📭")
        else:
            for name, mark in students.items():
                print(name, ":", mark)

    elif choice == "3":
        name = input("Enter name to search: ")
        if name in students:
            print("Marks:", students[name])
        else:
            print("Student not found ❌")

    elif choice == "4":
        name = input("Enter name to delete: ")
        if name in students:
            del students[name]
            print("Record deleted ❌")
        else:
            print("Student not found")

    elif choice == "5":
        print("Exit 👋")
        break

    else:
        print("Invalid choice ❌")