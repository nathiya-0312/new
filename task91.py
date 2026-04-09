# Sample dictionary
student_marks = {
    "Nathiya": 85,
    "Karthi": 78,
    "Kural": 92,
    "Sathya": 67,
    "Ravi": 74
}

# Sort by keys (alphabetically)
sorted_by_keys = dict(sorted(student_marks.items()))
print("--- Sorted by Names ---")
for student, marks in sorted_by_keys.items():
    print(f"{student}: {marks}")

# Sort by values (marks ascending)
sorted_by_values = dict(sorted(student_marks.items(), key=lambda item: item[1]))
print("\n--- Sorted by Marks (Ascending) ---")
for student, marks in sorted_by_values.items():
    print(f"{student}: {marks}")

# Sort by values (marks descending)
sorted_by_values_desc = dict(sorted(student_marks.items(), key=lambda item: item[1], reverse=True))
print("\n--- Sorted by Marks (Descending) ---")
for student, marks in sorted_by_values_desc.items():
    print(f"{student}: {marks}")