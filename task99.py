# Define the Book class
class Book:
    def __init__(self, title, author, copies):
        self.title = title
        self.author = author
        self.copies = copies  # Number of copies available

    # Display book details
    def display(self):
        print(f"Title: {self.title}, Author: {self.author}, Copies: {self.copies}")

    # Borrow a book
    def borrow(self):
        if self.copies > 0:
            self.copies -= 1
            print(f"You borrowed '{self.title}'. Remaining copies: {self.copies}")
        else:
            print(f"'{self.title}' is not available right now.")

    # Return a book
    def return_book(self):
        self.copies += 1
        print(f"You returned '{self.title}'. Available copies: {self.copies}")

# Example usage
book1 = Book("Python Programming", "Nathiya", 3)
book2 = Book("Data Structures", "Karthi", 2)

book1.display()
book1.borrow()
book1.borrow()
book1.borrow()
book1.borrow()  # No copies left
book1.return_book()
book1.display()