list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

# Common elements
common = [x for x in list1 if x in list2]
print("Common elements:", common)

# Elements in list1 but not in list2
unique1 = [x for x in list1 if x not in list2]
print("Unique in list1:", unique1)

# Elements in list2 but not in list1
unique2 = [x for x in list2 if x not in list1]
print("Unique in list2:", unique2)

# Check if lists are equal
if list1 == list2:
    print("Lists are equal ✅")
else:
    print("Lists are not equal ❌")