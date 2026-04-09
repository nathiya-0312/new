amount = float(input("Enter total amount: "))

if amount >= 1000:
    discount = amount * 0.20   # 20% discount
elif amount >= 500:
    discount = amount * 0.10   # 10% discount
else:
    discount = 0

final_amount = amount - discount

print("Discount:", discount)
print("Final Amount:", final_amount)