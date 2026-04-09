# Tuple is immutable
t = (1, 2, 3)

print("Original tuple:", t)

# Trying to change element
try:
    t[0] = 10
except TypeError as e:
    print("Error:", e)