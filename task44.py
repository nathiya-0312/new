numbers = [5, 2, 9, 1, 7,3,6,4]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] > numbers[j]:
            # swap
            numbers[i], numbers[j] = numbers[j], numbers[i]

print("Sorted list:", numbers)