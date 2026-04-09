# JSON-like data: list of dictionaries
data = [
    {"id": 1, "name": "Nathiya", "age": 20, "course": "Python"},
    {"id": 2, "name": "Karthi", "age": 22, "course": "Java"},
    {"id": 3, "name": "Sathya", "age": 21, "course": "C++"}
]

# Display all records
print("--- All Records ---")
for record in data:
    print(record)

# Add a new record
new_record = {"id": 4, "name": "Ravi", "age": 23, "course": "JavaScript"}
data.append(new_record)
print("\nRecord added successfully!")

# Update a record (change course of id=2)
for record in data:
    if record["id"] == 2:
        record["course"] = "Python"
        print("\nRecord updated successfully!")

# Delete a record (id=3)
data = [record for record in data if record["id"] != 3]
print("\nRecord deleted successfully!")

# Display final records
print("\n--- Final Records ---")
for record in data:
    print(record)