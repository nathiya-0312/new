numbers = [1, 2, 3, 4, 5]

# Left rotate by 1
first = numbers.pop(0)
numbers.append(first)

print("Left rotated list:", numbers)