# get number of subjects
n = int(input("Enter number of subjects: "))

marks = []

# add marks to list
for i in range(n):
    m = int(input("Enter mark: "))
    marks.append(m)

# display marks
print("Marks list:", marks)

# calculate average
total = sum(marks)
average = total / n

print("Total =", total)
print("Average =", average)