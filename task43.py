numbers =[1, 2, 2, 3, 4, 4, 5,8,9,7]
unique = []

for num in numbers:
    if num not in unique:
        unique.append(num)

print("After removing duplicates:", unique)