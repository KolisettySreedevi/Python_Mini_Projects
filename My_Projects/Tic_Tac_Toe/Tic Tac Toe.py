
import tkinter as tk
from tkinter import messagebox
import random

board = [""] * 9
game_active = True

def check_winner(player):
    winning_positions = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c] == player:
            return True

    return False


def show_result(player):
    global game_active

    game_active = False

    if player == "X":
        status_label.config(text="PLAYER X WINS!")
        messagebox.showinfo("Winner", "Congratulations! Player X Wins!")

    elif player == "O":
        status_label.config(text="COMPUTER O WINS!")
        messagebox.showinfo("Winner", "Computer O Wins!")

    else:
        status_label.config(text="MATCH DRAW!")
        messagebox.showinfo("Game Over", "Match Draw!")


def update_button(index, player):
    color = "#2563EB" if player == "X" else "#E11D48"

    buttons[index].config(
        text=player,
        fg=color,
        state="disabled"
    )


def computer_move():
    global game_active

    if not game_active:
        return

    empty_positions = [
        i for i in range(9) if board[i] == ""
    ]

    # Check whether computer can win
    for move in empty_positions:
        board[move] = "O"

        if check_winner("O"):
            update_button(move, "O")
            show_result("O")
            return

        board[move] = ""

    # Block player X from winning
    for move in empty_positions:
        board[move] = "X"

        if check_winner("X"):
            board[move] = "O"
            update_button(move, "O")

            if check_winner("O"):
                show_result("O")
            else:
                status_label.config(text="Your Turn (X)")
            return

        board[move] = ""

    # Choose random position
    move = random.choice(empty_positions)
    board[move] = "O"
    update_button(move, "O")

    if check_winner("O"):
        show_result("O")
    elif "" not in board:
        show_result("Draw")
    else:
        status_label.config(text="Your Turn (X)")


def player_move(index):
    if not game_active or board[index] != "":
        return

    board[index] = "X"
    update_button(index, "X")

    if check_winner("X"):
        show_result("X")
    elif "" not in board:
        show_result("Draw")
    else:
        status_label.config(text="Computer Thinking...")
        root.after(500, computer_move)


def restart_game():
    global board, game_active

    board = [""] * 9
    game_active = True

    for button in buttons:
        button.config(
            text="",
            state="normal"
        )

    status_label.config(text="Your Turn (X)")


root = tk.Tk()
root.title("Tic Tac Toe Game")
root.geometry("450x570")
root.configure(bg="#1E293B")
root.resizable(False, False)

title_label = tk.Label(
    root,
    text="TIC TAC TOE",
    font=("Arial", 27, "bold"),
    bg="#1E293B",
    fg="white"
)
title_label.pack(pady=25)

subtitle = tk.Label(
    root,
    text="HUMAN  VS  COMPUTER",
    font=("Arial", 15, "bold"),
    bg="#1E293B",
    fg="#38BDF8"
)
subtitle.pack()

status_label = tk.Label(
    root,
    text="Your Turn (X)",
    font=("Arial", 18, "bold"),
    bg="#1E293B",
    fg="#FACC15"
)
status_label.pack(pady=20)

game_frame = tk.Frame(root, bg="#1E293B")
game_frame.pack()

buttons = []

for i in range(9):
    button = tk.Button(
        game_frame,
        text="",
        font=("Arial", 35, "bold"),
        width=4,
        height=2,
        bg="white",
        relief="flat",
        command=lambda index=i: player_move(index)
    )

    button.grid(
        row=i // 3,
        column=i % 3,
        padx=6,
        pady=6
    )

    buttons.append(button)

restart_button = tk.Button(
    root,
    text="RESTART GAME",
    font=("Arial", 14, "bold"),
    bg="#22C55E",
    fg="white",
    width=18,
    relief="flat",
    command=restart_game
)
restart_button.pack(pady=25)

footer = tk.Label(
    root,
    text="PLAYER: X     COMPUTER: O",
    font=("Arial", 11),
    bg="#1E293B",
    fg="white"
)
footer.pack()

root.mainloop()
