text = "apple banana apple orange banana apple"
words = text.split()       # split sentence into list of words
unique_words = set(words)  # convert list to set to remove duplicates

print("Unique words:", unique_words)