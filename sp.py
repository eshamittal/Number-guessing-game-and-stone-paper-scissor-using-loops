import tkinter as tk
import random

c_score = 0
u_score = 0

choices = {
    1: "🪨 Stone",
    2: "📄 Paper",
    3: "✂️ Scissors"
}

def play(user):
    global c_score, u_score

    com = random.randint(1, 3)

    user_choice.config(text=f"You: {choices[user]}")
    comp_choice.config(text=f"Computer: {choices[com]}")

    if (
        (user == 1 and com == 3) or
        (user == 2 and com == 1) or
        (user == 3 and com == 2)
    ):
        u_score += 1
        result.config(text="🎉 You Won This Round!")

    elif user == com:
        result.config(text="🤝 Draw!")

    else:
        c_score += 1
        result.config(text="💻 Computer Won This Round!")

    score.config(text=f"Score → You: {u_score} | Computer: {c_score}")

    if u_score == 5:
        result.config(text="🏆 Congratulations! You Won The Game!")
        disable_buttons()

    elif c_score == 5:
        result.config(text="💻 Computer Won The Game!")
        disable_buttons()

def disable_buttons():
    stone_btn.config(state="disabled")
    paper_btn.config(state="disabled")
    scissors_btn.config(state="disabled")

root = tk.Tk()
root.title("Stone Paper Scissors")
root.geometry("500x400")

title = tk.Label(
    root,
    text="🎮 Stone Paper Scissors 🎮",
    font=("Arial", 18, "bold")
)
title.pack(pady=20)

score = tk.Label(
    root,
    text="Score → You: 0 | Computer: 0",
    font=("Arial", 14)
)
score.pack()

user_choice = tk.Label(root, text="", font=("Arial", 12))
user_choice.pack(pady=5)

comp_choice = tk.Label(root, text="", font=("Arial", 12))
comp_choice.pack(pady=5)

result = tk.Label(root, text="", font=("Arial", 14, "bold"))
result.pack(pady=20)

frame = tk.Frame(root)
frame.pack()

stone_btn = tk.Button(
    frame,
    text="🪨 Stone",
    font=("Arial", 12),
    width=12,
    command=lambda: play(1)
)
stone_btn.grid(row=0, column=0, padx=10)

paper_btn = tk.Button(
    frame,
    text="📄 Paper",
    font=("Arial", 12),
    width=12,
    command=lambda: play(2)
)
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = tk.Button(
    frame,
    text="✂️ Scissors",
    font=("Arial", 12),
    width=12,
    command=lambda: play(3)
)
scissors_btn.grid(row=0, column=2, padx=10)

root.mainloop()