qty= 3
price=400
total=qty*price
print(total)
import random

otp = random.randint(1000, 9999)
print("OTP:", otp)

inventory=["laptop",10,True,45.5]
print("list:",inventory)

salaries = [15000, 25000, 18000, 32000, 27000]

max_salary = max(salaries)

def check(x):
    return x == max_salary

highest = list(filter(check, salaries))

print("Highest Salary:", highest)

my_tuple = (1, 2, 3, 4)

print("Tuple:", my_tuple)

my_set = {1, 2, 3, 3, 4}

print("Set:", my_set)