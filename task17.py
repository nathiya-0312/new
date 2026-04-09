# simple chatbot

user = input("You: ").lower()

if user == "hello":
    print("Bot: Hi there! 👋")
elif user == "how are you":
    print("Bot: I'm fine, thank you 😊")
elif user == "what is your name":
    print("Bot: I'm a simple chatbot 🤖")
elif user == "bye":
    print("Bot: Goodbye! 👋")
else:
    print("Bot: Sorry, I don't understand 😅")