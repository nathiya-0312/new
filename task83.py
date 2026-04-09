# Initialize phonebook dictionary
phonebook = {
    "Nathiya": "9876543210",
    "Karthi": "9123456780",
    "Sathya": "9988776655"
}

while True:
    print("\n--- Phonebook Menu ---")
    print("1. Show all contacts")
    print("2. Add contact")
    print("3. Search contact")
    print("4. Update contact")
    print("5. Delete contact")
    print("6. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        print("\n--- All Contacts ---")
        for name, number in phonebook.items():
            print(f"{name}: {number}")
            
    elif choice == "2":
        name = input("Enter name: ")
        number = input("Enter phone number: ")
        phonebook[name] = number
        print(f"{name} added successfully.")
        
    elif choice == "3":
        name = input("Enter name to search: ")
        if name in phonebook:
            print(f"{name}: {phonebook[name]}")
        else:
            print("Contact not found.")
            
    elif choice == "4":
        name = input("Enter name to update: ")
        if name in phonebook:
            number = input("Enter new phone number: ")
            phonebook[name] = number
            print(f"{name} updated successfully.")
        else:
            print("Contact not found.")
            
    elif choice == "5":
        name = input("Enter name to delete: ")
        if name in phonebook:
            del phonebook[name]
            print(f"{name} deleted successfully.")
        else:
            print("Contact not found.")
            
    elif choice == "6":
        print("Exiting phonebook. Goodbye!")
        break
        
    else:
        print("Invalid choice. Try again.")