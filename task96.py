# Define the Student class
class Student:
    def __init__(self, name, marks):
        self.name = name      # Student's name
        self.marks = marks    # Student's marks (can be a number or list of subjects)

    # Method to display student details
    def display(self):
        print(f"Name: {self.name}")
        print(f"Marks: {self.marks}")

    # Optional: Method to calculate grade
    def grade(self):
        if isinstance(self.marks, (int, float)):  # If marks is a single number
            if self.marks >= 90:
                return "A"
            elif self.marks >= 70:
                return "B"
            elif self.marks >= 40:
                return "C"
            else:
                return "Fail"
        elif isinstance(self.marks, list):  # If marks is a list of subjects
            avg = sum(self.marks) / len(self.marks)
            if avg >= 90:
                return "A"
            elif avg >= 70:
                return "B"
            elif avg >= 40:
                return "C"
            else:
                return "Fail"

# Create student objects
student1 = Student("Nathiya", 85)
student2 = Student("Karthi", [75, 82, 90])  # Multiple subject marks

# Display details
student1.display()
print("Grade:", student1.grade())
print()
student2.display()
print("Grade:", student2.grade())