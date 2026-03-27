# Function to run the quiz
def run_quiz():

    # List of questions (each question is a dictionary)
    questions = [
        {
            "question": "What is the capital of India? ",
            "answer": "delhi"
        },
        {
            "question": "Which language is used for web apps? ",
            "answer": "javascript"
        },
        {
            "question": "Who developed Python? ",
            "answer": "guido van rossum"
        },
        {
            "question": "What is 5 + 3? ",
            "answer": "8"
        }
    ]

    # Variable to store score
    score = 0

    # Loop through each question
    for q in questions:

        # Take input from user and convert to lowercase
        user_answer = input(q["question"]).lower()

        # Check if answer is correct
        if user_answer == q["answer"]:
            print("✅ Correct!")
            score += 1   # Increase score
        else:
            print("❌ Wrong! Correct answer is:", q["answer"])

    # Display final score
    print("\nYour final score is:", score, "/", len(questions))


# Main program starts here
while True:

    # Call the quiz function
    run_quiz()

    # Ask user if they want to play again
    choice = input("\nDo you want to play again? (yes/no): ").lower()

    # Exit condition
    if choice != "yes":
        print("Thanks for playing! 😊")
        break   # Stop the loop
