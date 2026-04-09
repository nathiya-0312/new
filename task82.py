# Sample text
text = "nathiya loves python and nathiya also likes data and python"

# Split text into words
words = text.split()

# Initialize dictionary to store frequency
word_freq = {}

# Count frequency of each word
for word in words:
    if word in word_freq:
        word_freq[word] += 1
    else:
        word_freq[word] = 1

# Display word frequency
print("--- Word Frequency ---")
for word, freq in word_freq.items():
    print(f"{word}: {freq}")