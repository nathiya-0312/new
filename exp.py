# Input two numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Operations
add = num1 + num2
sub = num1 - num2
mul = num1 * num2

# Division (check for zero)
if num2 != 0:
    div = num1 / num2
else:
    div = "Cannot divide by zero"


print("\n--- Results ---")
print("Addition:", add)
print("Subtraction:", sub)
print("Multiplication:", mul)
print("Division:", div)