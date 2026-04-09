# Define the Employee class
class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    # Method to display employee details
    def display(self):
        print(f"Employee ID: {self.emp_id}")
        print(f"Name: {self.name}")
        print(f"Salary: ₹{self.salary}")

    # Method to update salary
    def update_salary(self, new_salary):
        if new_salary >= 0:
            self.salary = new_salary
            print(f"Salary updated to ₹{self.salary}")
        else:
            print("Salary cannot be negative!")

# Create employee objects
emp1 = Employee(101, "Nathiya", 50000)
emp2 = Employee(102, "Karthi", 60000)

# Display details
emp1.display()
print()
emp2.display()
print()

# Update salary
emp1.update_salary(55000)
emp1.display()