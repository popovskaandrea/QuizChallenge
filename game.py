
import random
from questions import questions


def play_game():
    print("\n" + "=" * 45)
    print("          QUIZ CHALLENGE")
    print("=" * 45)

    print("\nChoose difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    levels = {
        "1": "Easy",
        "2": "Medium",
        "3": "Hard"
    }

    choice = input("\nEnter your choice (1-3): ")

    while choice not in levels:
        print("Invalid choice! Try again.")
        choice = input("Enter your choice (1-3): ")

    difficulty = levels[choice]
    selected_questions = questions[difficulty].copy()

    random.shuffle(selected_questions)

    score = 0
    lives = 3

    for number, question in enumerate(selected_questions, start=1):

        if lives == 0:
            break

        print("\n" + "-" * 45)
        print(f"Question {number}/5")
        print(f"Lives: {lives} | Score: {score}")
        print("-" * 45)

        print(question["question"])

        for option in question["options"]:
            print(option)

        answer = input("\nYour answer (A/B/C/D): ").upper()

        while answer not in ["A", "B", "C", "D"]:
            print("Please enter A, B, C or D.")
            answer = input("Your answer: ").upper()

        if answer == question["answer"]:
            print("Correct answer!")
            score += 10
        else:
            print("Wrong answer!")
            print("Correct answer:", question["answer"])
            lives -= 1

    print("\n" + "=" * 45)
    print("             GAME OVER")
    print("=" * 45)
    print("Final score:", score)
    print("Remaining lives:", lives)

    if score >= 40:
        print("Rank: EXPERT")
    elif score >= 20:
        print("Rank: INTERMEDIATE")
    else:
        print("Rank: BEGINNER")
