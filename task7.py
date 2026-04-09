age = int(input("Enter your age: "))

if age >= 18:
    print("You can Vote and Drive")
elif age >= 16:
    print("You can Drive but not Vote")
else:
    print("You cannot Vote or Drive")