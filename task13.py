balance = 15000   # initial balance

amount = int(input("Enter amount to withdraw: "))

if amount <= 0:
    print("Invalid amount ❌")
elif amount > balance:
    print("Insufficient balance ❌")
else:
    balance = balance - amount
    print("Withdrawal successful ✅")
    print("Remaining balance:", balance)