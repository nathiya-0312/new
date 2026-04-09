# Initialize inventory dictionary
inventory = {
    "Pen": 50,
    "Notebook": 30,
    "Eraser": 20
}

while True:
    print("\n--- Inventory Menu ---")
    print("1. Show inventory")
    print("2. Add item")
    print("3. Update item quantity")
    print("4. Delete item")
    print("5. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        print("\n--- Current Inventory ---")
        for item, qty in inventory.items():
            print(f"{item}: {qty}")
            
    elif choice == "2":
        item = input("Enter item name: ")
        qty = int(input("Enter quantity: "))
        if item in inventory:
            inventory[item] += qty
            print(f"{qty} added to existing item {item}.")
        else:
            inventory[item] = qty
            print(f"{item} added to inventory.")
            
    elif choice == "3":
        item = input("Enter item name to update: ")
        if item in inventory:
            qty = int(input("Enter new quantity: "))
            inventory[item] = qty
            print(f"{item} quantity updated to {qty}.")
        else:
            print("Item not found in inventory.")
            
    elif choice == "4":
        item = input("Enter item name to delete: ")
        if item in inventory:
            del inventory[item]
            print(f"{item} removed from inventory.")
        else:
            print("Item not found in inventory.")
            
    elif choice == "5":
        print("Exiting Inventory System. Goodbye!")
        break
        
    else:
        print("Invalid choice. Try again.")