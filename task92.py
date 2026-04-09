# Sample string
text = "nathiya loves python"

# Initialize dictionary
char_count = {}

# Count each character
for char in text:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1

# Display character counts
print("--- Character Frequency ---")
for char, count in char_count.items():
    if char != " ":
        print(f"'{char}': {count}")