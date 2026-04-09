# Friends of Alice
friends_Alice = {"Bob", "Charlie", "David", "Eve"}

# Friends of Bob
friends_Bob = {"Charlie", "Eve", "Frank", "Grace"}

# Find common friends using intersection
common_friends = friends_Alice & friends_Bob  # or friends_Alice.intersection(friends_Bob)

print("Alice's friends:", friends_Alice)
print("Bob's friends:", friends_Bob)
print("Common friends:", common_friends)