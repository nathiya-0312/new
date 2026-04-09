cart = []

while True:
    print("\n--- Shopping Cart ---")
    print("1. Add item")
    print("2. Remove item")
    print("3. View cart")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter item name: ")
        cart.append(item)
        print(item, "added to cart ✅")

    elif choice == "2":
        item = input("Enter item to remove: ")
        if item in cart:
            cart.remove(item)
            print(item, "removed ❌")
        else:
            print("Item not found")

    elif choice == "3":
        if len(cart) == 0:
            print("Cart is empty 🛒")
        else:
            print("Your cart:", cart)

    elif choice == "4":
        print("Thank you for shopping 🙏")
        break

    else:
        print("Invalid choice ❌")