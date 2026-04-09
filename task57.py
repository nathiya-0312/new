numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,22,86,45,6]

# Even numbers
even = []
for num in numbers:
    if num % 2 == 0:
        even.append(num)

print("Even numbers:", even)

# Odd numbers
odd = []
for num in numbers:
    if num % 2 != 0:
        odd.append(num)

print("Odd numbers:", odd)