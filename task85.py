# Dictionary of student marks
student_marks = {
    "Nathiya": 85,
    "Karthi": 78,
    "Kural": 92,
    "Sathya": 67,
    "Ravi": 74
}

# Function to determine grade
def get_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

# Display student grades
print("--- Student Grades ---")
for student, marks in student_marks.items():
    grade = get_grade(marks)
    print(f"{student}: Marks = {marks}, Grade = {grade}")