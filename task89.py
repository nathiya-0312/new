# Dictionary storing username: password
users = {
    "Nathiya": "n123",
    "Karthi": "k456",
    "Sathya": "s789",
    "Ravi": "r321"
}

MAX_ATTEMPTS = 3
attempts = 0

print("--- Welcome to Login System ---")

while attempts < MAX_ATTEMPTS:
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    if username in users and users[username] == password:
        print(f"Login successful! Welcome {username}.")
        break
    else:
        attempts += 1
        print(f"Invalid username or password. Attempts left: {MAX_ATTEMPTS - attempts}")
else:
    print("Maximum login attempts exceeded. Try again later.")