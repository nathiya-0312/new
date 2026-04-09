expenses = []

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        expenses.append({"name": name, "amount": amount, "category": category})
        print("Expense added ✅")

    elif choice == "2":
        if not expenses:
            print("No expenses yet 📭")
        else:
            for i, exp in enumerate(expenses, 1):
                print(f"{i}. {exp['name']} - {exp['amount']} ({exp['category']})")

    elif choice == "3":
        total = sum(exp['amount'] for exp in expenses)
        print("Total Expense =", total)

    elif choice == "4":
        print("Goodbye 👋")
        break

    else:
        print("Invalid choice ❌")