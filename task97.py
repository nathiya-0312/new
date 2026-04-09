# Define the BankAccount class
class BankAccount:
    def __init__(self, account_name, balance=0):
        self.account_name = account_name
        self.balance = balance  # Initial balance, default 0

    # Method to deposit money
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited. New balance: ₹{self.balance}")
        else:
            print("Deposit amount must be positive!")

    # Method to withdraw money
    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                print(f"₹{amount} withdrawn. Remaining balance: ₹{self.balance}")
            else:
                print("Insufficient balance!")
        else:
            print("Withdrawal amount must be positive!")

    # Method to check balance
    def check_balance(self):
        print(f"Account: {self.account_name}, Balance: ₹{self.balance}")

# Create a bank account object
account1 = BankAccount("Nathiya", 5000)

# Operations
account1.check_balance()
account1.deposit(2000)
account1.withdraw(1500)
account1.withdraw(6000)  # Trying to withdraw more than balance
account1.check_balance()