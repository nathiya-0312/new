# Quiz questions dictionary
quiz = {
    "What is the capital of India?": "New Delhi",
    "Who is known as the Father of Computers?": "Charles Babbage",
    "What is 5 + 7?": "12",
    "Which language is used for web development?": "Python"
}

score = 0  # Initialize score

print("--- Welcome to the Quiz ---")

# Loop through questions
for question, answer in quiz.items():
    user_answer = input(question + " ")
    if user_answer.strip().lower() == answer.lower():
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! Correct answer is: {answer}")

print(f"\nYour final score: {score}/{len(quiz)}")