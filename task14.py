# get user input
weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (meters): "))

# calculate BMI
bmi = weight / (height ** 2)

print("Your BMI is:", round(bmi, 2))


if bmi < 18.5:
    print("Category: Underweight ❌")
elif bmi < 24.9:
    print("Category: Normal weight ✅")
elif bmi < 29.9:
    print("Category: Overweight ⚠️")
else:
    print("Category: Obese ❗")