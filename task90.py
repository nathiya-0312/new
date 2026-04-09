# Product catalog: list of dictionaries
catalog = [
    {"id": 1, "name": "Laptop", "price": 50000, "quantity": 10},
    {"id": 2, "name": "Mouse", "price": 500, "quantity": 50},
    {"id": 3, "name": "Keyboard", "price": 1200, "quantity": 30}
]

while True:
    print("\n--- Product Catalog ---")
    print("1. Show all products")
    print("2. Add product")
    print("3. Update product")
    print("4. Delete product")
    print("5. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        print("\n--- All Products ---")
        for product in catalog:
            print(f"ID: {product['id']}, Name: {product['name']}, Price: ₹{product['price']}, Quantity: {product['quantity']}")
    
    elif choice == "2":
        product_id = int(input("Enter product ID: "))
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        quantity = int(input("Enter product quantity: "))
        catalog.append({"id": product_id, "name": name, "price": price, "quantity": quantity})
        print(f"{name} added successfully!")
    
    elif choice == "3":
        product_id = int(input("Enter product ID to update: "))
        for product in catalog:
            if product["id"] == product_id:
                product["name"] = input("Enter new name: ")
                product["price"] = float(input("Enter new price: "))
                product["quantity"] = int(input("Enter new quantity: "))
                print("Product updated successfully!")
                break
        else:
            print("Product ID not found.")
    
    elif choice == "4":
        product_id = int(input("Enter product ID to delete: "))
        catalog = [p for p in catalog if p["id"] != product_id]
        print("Product deleted successfully!")
    
    elif choice == "5":
        print("Exiting Product Catalog. Goodbye!")
        break
    
    else:
        print("Invalid choice. Try again.")