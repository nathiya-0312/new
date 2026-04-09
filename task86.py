# Initialize employee salary dictionary
employees = {
    "Nathiya": 50000,
    "Karthi": 45000,
    "Kural": 60000,
    "Sathya": 40000,
    "Ravi": 48000
}

while True:
    print("\n--- Employee Salary Management ---")
    print("1. Show all salaries")
    print("2. Add employee")
    print("3. Update salary")
    print("4. Delete employee")
    print("5. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        print("\n--- Employee Salaries ---")
        for name, salary in employees.items():
            print(f"{name}: ₹{salary}")
            
    elif choice == "2":
        name = input("Enter employee name: ")
        salary = int(input("Enter salary: "))
        employees[name] = salary
        print(f"{name} added with salary ₹{salary}.")
        
    elif choice == "3":
        name = input("Enter employee name to update salary: ")
        if name in employees:
            salary = int(input("Enter new salary: "))
            employees[name] = salary
            print(f"{name}'s salary updated to ₹{salary}.")
        else:
            print("Employee not found.")
            
    elif choice == "4":
        name = input("Enter employee name to delete: ")
        if name in employees:
            del employees[name]
            print(f"{name} removed from records.")
        else:
            print("Employee not found.")
            
    elif choice == "5":
        print("Exiting Employee Salary Management. Goodbye!")
        break
        
    else:
        print("Invalid choice. Try again.")