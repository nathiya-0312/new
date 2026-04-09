total = 0

print("---- MENU ----")
print("1. Burger - 120")
print("2. Pizza - 250")
print("3. Sandwich - 80")
print("4. Coffee - 50")

choice = int(input("Enter your choice (1-4): "))

if choice == 1:
    qty = int(input("Enter quantity: "))
    total = 120 * qty
    print("Burger added! Cost =", total)

elif choice == 2:
    qty = int(input("Enter quantity: "))
    total = 250 * qty
    print("Pizza added! Cost =", total)

elif choice == 3:
    qty = int(input("Enter quantity: "))
    total = 80 * qty
    print("Sandwich added! Cost =", total)

elif choice == 4:
    qty = int(input("Enter quantity: "))
    total = 50 * qty
    print("Coffee added! Cost =", total)

else:
    print("Invalid choice ")

print("Total amount to pay:", total)
print("Thank you! ")