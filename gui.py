
import tkinter as tk
from tkinter import messagebox
import random

from questions import questions


# ==============================
# MAIN WINDOW
# ==============================

window = tk.Tk()
window.title("Quiz Challenge - Python Edition")
window.geometry("900x750")
window.configure(bg="#111827")
window.resizable(False, False)


# COLORS
BG = "#111827"
PURPLE = "#7C3AED"
LIGHT_PURPLE = "#A78BFA"
WHITE = "#FFFFFF"
GRAY = "#9CA3AF"
GREEN = "#16A34A"
RED = "#DC2626"


# GAME VARIABLES
selected_questions = []
current_question = 0
score = 0
lives = 3
difficulty = ""


# ==============================
# CLEAR WINDOW
# ==============================

def clear_window():
    for widget in window.winfo_children():
        widget.destroy()


# ==============================
# MAIN MENU
# ==============================

def show_menu():
    clear_window()

    tk.Label(
        window,
        text="QUIZ CHALLENGE",
        font=("Arial", 36, "bold"),
        fg=LIGHT_PURPLE,
        bg=BG
    ).pack(pady=(80, 5))

    tk.Label(
        window,
        text="PYTHON EDITION",
        font=("Arial", 15, "bold"),
        fg=WHITE,
        bg=BG
    ).pack(pady=5)

    tk.Label(
        window,
        text="Test your knowledge. Beat the challenge!",
        font=("Arial", 12),
        fg=GRAY,
        bg=BG
    ).pack(pady=20)

    create_button("START GAME", show_difficulty, 30).pack(pady=12)
    create_button("INSTRUCTIONS", show_instructions, 30).pack(pady=12)
    create_button("EXIT", exit_game, 30).pack(pady=12)

    tk.Label(
        window,
        text="Developed with Python",
        font=("Arial", 10),
        fg=GRAY,
        bg=BG
    ).pack(side="bottom", pady=20)


# ==============================
# BUTTON DESIGN
# ==============================

def create_button(text, command, width=25):
    return tk.Button(
        window,
        text=text,
        command=command,
        font=("Arial", 13, "bold"),
        bg=PURPLE,
        fg=WHITE,
        activebackground=LIGHT_PURPLE,
        activeforeground=WHITE,
        width=width,
        height=2,
        bd=0,
        cursor="hand2"
    )


# ==============================
# INSTRUCTIONS
# ==============================

def show_instructions():
    messagebox.showinfo(
        "How to Play",
        "QUIZ CHALLENGE RULES\n\n"
        "1. Choose your difficulty.\n"
        "2. Answer each question.\n"
        "3. Correct answer = 10 points.\n"
        "4. You have 3 lives.\n"
        "5. Every wrong answer costs one life.\n"
        "6. Try to get the highest score!"
    )


# ==============================
# DIFFICULTY SELECTION
# ==============================

def show_difficulty():
    clear_window()

    tk.Label(
        window,
        text="SELECT DIFFICULTY",
        font=("Arial", 30, "bold"),
        fg=LIGHT_PURPLE,
        bg=BG
    ).pack(pady=(90, 40))

    create_button(
        "EASY",
        lambda: start_game("Easy"),
        25
    ).pack(pady=12)

    create_button(
        "MEDIUM",
        lambda: start_game("Medium"),
        25
    ).pack(pady=12)

    create_button(
        "HARD",
        lambda: start_game("Hard"),
        25
    ).pack(pady=12)

    tk.Button(
        window,
        text="BACK TO MENU",
        command=show_menu,
        bg=BG,
        fg=GRAY,
        bd=0,
        cursor="hand2"
    ).pack(pady=25)
   

# ==============================
# START GAME
# ==============================

def start_game(level):
    global selected_questions
    global current_question, score, lives, difficulty

    difficulty = level
    selected_questions = questions[level].copy()

    random.shuffle(selected_questions)

    current_question = 0
    score = 0
    lives = 3

    show_question()


# ==============================
# DISPLAY QUESTION
# ==============================

def show_question():
    global current_question

    if current_question >= len(selected_questions) or lives <= 0:
        finish_game()
        return

    clear_window()

    question_data = selected_questions[current_question]

    tk.Label(
        window,
        text="QUIZ CHALLENGE",
        font=("Arial", 25, "bold"),
        fg=LIGHT_PURPLE,
        bg=BG
    ).pack(pady=(30, 10))

    tk.Label(
        window,
        text=f"LEVEL: {difficulty.upper()}",
        font=("Arial", 12, "bold"),
        fg=GRAY,
        bg=BG
    ).pack(pady=5)

    tk.Label(
        window,
        text=f"QUESTION {current_question + 1}/{len(selected_questions)}",
        font=("Arial", 14, "bold"),
        fg=WHITE,
        bg=BG
    ).pack(pady=15)

    tk.Label(
        window,
        text=f"SCORE: {score}       LIVES: {'♥ ' * lives}",
        font=("Arial", 14, "bold"),
        fg=LIGHT_PURPLE,
        bg=BG
    ).pack(pady=10)

    tk.Label(
        window,
        text=question_data["question"],
        font=("Arial", 17, "bold"),
        fg=WHITE,
        bg=BG,
        wraplength=750
    ).pack(pady=35)

    global answer_buttons
    answer_buttons = []

    for option in question_data["options"]:
        letter = option[0]

        button = tk.Button(
            window,
            text=option,
            font=("Arial", 12, "bold"),
            bg="#273449",
            fg=WHITE,
            activebackground=PURPLE,
            activeforeground=WHITE,
            width=55,
            height=2,
            bd=0,
            cursor="hand2",
            command=lambda answer=letter: check_answer(answer)
        )

        button.pack(pady=6)
        answer_buttons.append(button)

    global feedback_label
    feedback_label = tk.Label(
        window,
        text="",
        font=("Arial", 13, "bold"),
        bg=BG,
        fg=WHITE
    )
    feedback_label.pack(pady=12)

    global next_button
    next_button = create_button("NEXT QUESTION", next_question, 25)
    next_button.pack(pady=10)
    next_button.config(state="disabled")


# ==============================
# CHECK ANSWER
# ==============================

def check_answer(answer):
    global score, lives

    correct_answer = selected_questions[current_question]["answer"]

    for button in answer_buttons:
        button.config(state="disabled")

    if answer == correct_answer:
        score += 10
        feedback_label.config(
            text="CORRECT! +10 POINTS",
            fg=GREEN
        )
    else:
        lives -= 1
        feedback_label.config(
            text=f"WRONG! Correct answer: {correct_answer}",
            fg=RED
        )

    next_button.config(state="normal")


# ==============================
# NEXT QUESTION
# ==============================

def next_question():
    global current_question

    current_question += 1
    show_question()


# ==============================
# GAME RESULTS
# ==============================

def finish_game():
    clear_window()

    tk.Label(
        window,
        text="GAME OVER",
        font=("Arial", 35, "bold"),
        fg=LIGHT_PURPLE,
        bg=BG
    ).pack(pady=(100, 25))

    tk.Label(
        window,
        text=f"Your score: {score}/{len(selected_questions) * 10}",
        font=("Arial", 22, "bold"),
        fg=WHITE,
        bg=BG
    ).pack(pady=15)

    if score >= 40:
        rank = "EXPERT"
    elif score >= 20:
        rank = "INTERMEDIATE"
    else:
        rank = "BEGINNER"

    tk.Label(
        window,
        text=f"YOUR RANK: {rank}",
        font=("Arial", 18, "bold"),
        fg=LIGHT_PURPLE,
        bg=BG
    ).pack(pady=15)

    create_button("PLAY AGAIN", show_difficulty, 25).pack(pady=12)
    create_button("MAIN MENU", show_menu, 25).pack(pady=12)


# ==============================
# EXIT
# ==============================

def exit_game():
    if messagebox.askyesno(
        "Exit Game",
        "Are you sure you want to exit?"
    ):
        window.destroy()


# ==============================
# RUN APPLICATION
# ==============================

show_menu()
window.mainloop()
