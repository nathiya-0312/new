# stored username and password
correct_username = "nathiya"
correct_password = "123456"

# user input
username = input("Enter username: ")
password = input("Enter password: ")

# check login
if username == correct_username and password == correct_password:
    print("Login Successful ✅")
else:
    print("Invalid Username or Password ❌")