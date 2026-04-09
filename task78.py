# All enrolled students
all_students = {"Alice", "Bob", "Charlie", "David", "Eve"}

# Students who attended today
attended = set()

# Mark attendance
while True:
    name = input("Enter student name who attended (or 'done' to finish): ")
    if name.lower() == "done":
        break
    elif name in all_students:
        attended.add(name)
    else:
        print("Student not found in the list!")

# Calculate absent students
absent = all_students - attended

# Display results
print("\n--- Attendance Report ---")
print("Total students:", len(all_students))
print("Attended:", attended)
print("Absent:", absent)