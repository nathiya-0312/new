age = int(input("Enter your age: "))
has_id = input("Do you have ID (yes/no): ")

if age >= 18:
    if has_id == "yes":
        print("You can vote")
    else:
        print("ID required to vote")
else:
    print("You are not eligible to vote")