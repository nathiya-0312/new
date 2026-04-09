units = int(input("Enter units: "))

if units <= 100:
    bill = units * 1.5
elif units <= 200:
    bill = (100 * 1.5) + (units - 100) * 2.5
else:
    bill = (100 * 1.5) + (100 * 2.5) + (units - 200) * 4

tax = bill * 0.05   # 5% tax
total = bill + tax

print("Bill:", bill)
print("Tax:", tax)
print("Total Amount:", total)