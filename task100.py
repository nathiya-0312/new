# Define the Cart class
class Cart:
    def __init__(self):
        self.items = {}  # Dictionary to store item_name: price

    # Add item to cart
    def add_item(self, item_name, price):
        self.items[item_name] = price
        print(f"'{item_name}' added to cart for ₹{price}")

    # Remove item from cart
    def remove_item(self, item_name):
        if item_name in self.items:
            del self.items[item_name]
            print(f"'{item_name}' removed from cart")
        else:
            print(f"'{item_name}' not found in cart")

    # View cart items
    def view_cart(self):
        if self.items:
            print("Cart Items:")
            for item, price in self.items.items():
                print(f"{item}: ₹{price}")
        else:
            print("Cart is empty")

    # Calculate total
    def total(self):
        total_price = sum(self.items.values())
        print(f"Total Amount: ₹{total_price}")
        return total_price

# Example usage
cart = Cart()
cart.add_item("Shoes", 1200)
cart.add_item("T-Shirt", 500)
cart.view_cart()
cart.total()
cart.remove_item("Shoes")
cart.view_cart()
cart.total()