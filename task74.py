set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

diff1 = set1.difference(set2)  # elements in set1 not in set2
diff2 = set2.difference(set1)  # elements in set2 not in set1

print("Set1 - Set2:", diff1)
print("Set2 - Set1:", diff2)