correct_password = "kural"
attempts = 0

while attempts < 3:
    password = input("Enter password: ")

    if password == correct_password:
        print("Access Granted ✅")
        break
    else:
        print("Wrong password ❌")
        attempts += 1

if attempts == 3:
    print("Account Locked 🔒")