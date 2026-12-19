import tkinter as tk
import random

words = [
    "PYTHON", "APPLE", "TIGER", "SCHOOL",
    "COMPUTER", "FLOWER", "GARDEN", "ORANGE",
    "PROGRAM", "MONKEY"
]

root = tk.Tk()
root.title("Hangman Game")
root.geometry("750x700")
root.configure(bg="#F4F6FA")
root.resizable(False, False)

word = ""
guessed_letters = []
wrong_guesses = 0
max_attempts = 6
game_over = False

def draw_hangman():
    canvas.delete("all")

    canvas.create_line(60, 260, 220, 260, width=5, fill="#34495E")
    canvas.create_line(100, 260, 100, 40, width=5, fill="#34495E")
    canvas.create_line(100, 40, 200, 40, width=5, fill="#34495E")
    canvas.create_line(200, 40, 200, 70, width=4, fill="#34495E")

    if wrong_guesses >= 1:
        canvas.create_oval(175, 70, 225, 120, width=4, outline="#E74C3C")
    if wrong_guesses >= 2:
        canvas.create_line(200, 120, 200, 190, width=4, fill="#E74C3C")
    if wrong_guesses >= 3:
        canvas.create_line(200, 135, 160, 165, width=4, fill="#E74C3C")
    if wrong_guesses >= 4:
        canvas.create_line(200, 135, 240, 165, width=4, fill="#E74C3C")
    if wrong_guesses >= 5:
        canvas.create_line(200, 190, 165, 230, width=4, fill="#E74C3C")
    if wrong_guesses >= 6:
        canvas.create_line(200, 190, 235, 230, width=4, fill="#E74C3C")

def update_display():
    display = "  ".join(
        letter if letter in guessed_letters else "_"
        for letter in word
    )
    word_label.config(text=display)

    attempts_label.config(
        text=f"Wrong Attempts: {wrong_guesses}/{max_attempts}"
    )

def guess_letter(letter):
    global wrong_guesses, game_over

    if game_over or letter in guessed_letters:
        return

    guessed_letters.append(letter)
    buttons[letter].config(
        state="disabled",
        bg="#BDC3C7",
        fg="white"
    )

    if letter not in word:
        wrong_guesses += 1
        draw_hangman()

    update_display()

    if all(letter in guessed_letters for letter in word):
        status_label.config(text="🎉 YOU WON!", fg="#27AE60")
        game_over = True
    elif wrong_guesses >= max_attempts:
        status_label.config(
            text=f"GAME OVER! Word: {word}",
            fg="#E74C3C"
        )
        game_over = True

def restart_game():
    global word, guessed_letters, wrong_guesses, game_over

    word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0
    game_over = False

    for letter, button in buttons.items():
        button.config(
            state="normal",
            bg="#3498DB",
            fg="white"
        )

    status_label.config(text="Guess the hidden word!", fg="#34495E")
    draw_hangman()
    update_display()

title = tk.Label(
    root,
    text="🎮 HANGMAN GAME",
    font=("Arial", 28, "bold"),
    bg="#F4F6FA",
    fg="#2C3E50"
)
title.pack(pady=15)

subtitle = tk.Label(
    root,
    text="Guess the correct word before the man is hanged!",
    font=("Arial", 12),
    bg="#F4F6FA",
    fg="#7F8C8D"
)
subtitle.pack()

canvas = tk.Canvas(
    root,
    width=300,
    height=280,
    bg="white",
    highlightthickness=0
)
canvas.pack(pady=15)

word_label = tk.Label(
    root,
    text="",
    font=("Arial", 27, "bold"),
    bg="#F4F6FA",
    fg="#2C3E50"
)
word_label.pack(pady=10)

attempts_label = tk.Label(
    root,
    text="Wrong Attempts: 0/6",
    font=("Arial", 14, "bold"),
    bg="#F4F6FA",
    fg="#E67E22"
)
attempts_label.pack(pady=5)

status_label = tk.Label(
    root,
    text="Guess the hidden word!",
    font=("Arial", 15, "bold"),
    bg="#F4F6FA",
    fg="#34495E"
)
status_label.pack(pady=10)

keyboard_frame = tk.Frame(root, bg="#F4F6FA")
keyboard_frame.pack(pady=10)

buttons = {}

for index, letter in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
    button = tk.Button(
        keyboard_frame,
        text=letter,
        font=("Arial", 12, "bold"),
        width=4,
        height=1,
        bg="#3498DB",
        fg="white",
        activebackground="#2980B9",
        command=lambda l=letter: guess_letter(l)
    )

    button.grid(
        row=index // 9,
        column=index % 9,
        padx=4,
        pady=5
    )

    buttons[letter] = button

restart_button = tk.Button(
    root,
    text="🔄 RESTART GAME",
    font=("Arial", 13, "bold"),
    bg="#27AE60",
    fg="white",
    width=20,
    command=restart_game
)
restart_button.pack(pady=15)

restart_game()

root.mainloop()
