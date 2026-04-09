num = int(input("Enter number: "))
temp = num                 # store original number
power = len(str(num))      # count digits
total = 0

while temp > 0:
    digit = temp % 10      # get last digit
    total += digit ** power  # power and add
    temp = temp // 10      # remove last digit

if total == num:
    print("Armstrong Number ✅")
else:
    print("Not Armstrong ❌")