
from game import play_game


def show_menu():
    print("\n")
    print("=" * 50)
    print("          QUIZ CHALLENGE")
    print("             PYTHON EDITION")
    print("=" * 50)
    print()
    print("       [1]  START GAME")
    print("       [2]  INSTRUCTIONS")
    print("       [3]  EXIT")
    print()
    print("=" * 50)


def show_instructions():
    print("\n" + "=" * 50)
    print("              HOW TO PLAY")
    print("=" * 50)
    print("1. Choose your difficulty level.")
    print("2. Answer each question using A, B, C or D.")
    print("3. Every correct answer gives you 10 points.")
    print("4. You have 3 lives.")
    print("5. Wrong answers cost you one life.")
    print("6. Try to achieve the highest score!")
    print("=" * 50)


def main():
    while True:
        show_menu()

        choice = input("\nSelect an option (1-3): ")

        if choice == "1":
            play_game()

        elif choice == "2":
            show_instructions()
            input("\nPress Enter to return to the main menu...")

        elif choice == "3":
            print("\nThank you for playing Quiz Challenge!")
            print("See you next time!")
            break

        else:
            print("\nInvalid option! Please choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
