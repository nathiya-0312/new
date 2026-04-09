# Sample library catalog (list of dictionaries)
library = [
    {"id": 1, "title": "Python Basics", "author": "Nathiya", "quantity": 5},
    {"id": 2, "title": "Java Fundamentals", "author": "Karthi", "quantity": 3},
    {"id": 3, "title": "Data Structures", "author": "Sathya", "quantity": 4}
]

def show_books():
    print("\n--- Library Catalog ---")
    for book in library:
        print(f"ID: {book['id']}, Title: {book['title']}, Author: {book['author']}, Quantity: {book['quantity']}")

while True:
    print("\n--- Library Management ---")
    print("1. Show all books")
    print("2. Add book")
    print("3. Issue book")
    print("4. Return book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_books()

    elif choice == "2":
        book_id = int(input("Enter book ID: "))
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        quantity = int(input("Enter quantity: "))
        library.append({"id": book_id, "title": title, "author": author, "quantity": quantity})
        print(f"{title} added successfully!")

    elif choice == "3":
        book_id = int(input("Enter book ID to issue: "))
        for book in library:
            if book["id"] == book_id:
                if book["quantity"] > 0:
                    book["quantity"] -= 1
                    print(f"Book '{book['title']}' issued successfully!")
                else:
                    print("Book not available!")
                break
        else:
            print("Book ID not found.")

    elif choice == "4":
        book_id = int(input("Enter book ID to return: "))
        for book in library:
            if book["id"] == book_id:
                book["quantity"] += 1
                print(f"Book '{book['title']}' returned successfully!")
                break
        else:
            print("Book ID not found.")

    elif choice == "5":
        print("Exiting Library Management System. Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")