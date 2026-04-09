numbers = [30, 49, 20, 98, 12,65]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number =", largest)