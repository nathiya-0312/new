# Sample contact dictionary
contacts = {
    "Nathiya": "9876543210",
    "Karthi": "9123456780",
    "Sathya": "9988776655",
    "Ravi": "9871234560"
}

print("--- Contact Search System ---")
search_name = input("Enter name to search: ")

# Search for exact or partial matches
found = False
for name, number in contacts.items():
    if search_name.lower() in name.lower():
        print(f"Found: {name} - {number}")
        found = True

if not found:
    print("No contact found with that name.")