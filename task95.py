# Original dictionary
student_marks = {
    "Nathiya": 85,
    "Karthi": 78,
    "Kural": 92
}

# Swap keys and values
swapped_dict = {value: key for key, value in student_marks.items()}

# Display original and swapped dictionary
print("Original Dictionary:")
print(student_marks)

print("\nSwapped Dictionary:")
print(swapped_dict)