# Student marks dictionary with new names
student_marks = {
    "Nathiya": 85,
    "Karthi": 78,
    "Kural": 92,
    "Sathya": 67,
    "Ravi": 74
}

# Display all student marks
print("--- Student Marks ---")
for student, marks in student_marks.items():
    print(f"{student}: {marks}")

# Calculate average
average = sum(student_marks.values()) / len(student_marks)
print(f"\nClass average: {average:.2f}")

# Find highest and lowest marks
highest = max(student_marks, key=student_marks.get)
lowest = min(student_marks, key=student_marks.get)

print(f"Highest marks: {highest} ({student_marks[highest]})")
print(f"Lowest marks: {lowest} ({student_marks[lowest]})")