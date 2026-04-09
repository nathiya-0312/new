import random

n = int(input("How many random numbers? "))
numbers = []

for i in range(n):
    num = random.randint(1, 100)  # numbers from 1 to 100
    numbers.append(num)

print("Random numbers list:", numbers)