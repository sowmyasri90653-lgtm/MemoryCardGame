import tkinter as tk
import random
from functools import partial

# Initialize main window
root = tk.Tk()
root.title("Memory Card Game")
root.geometry("400x400")

# Card data
symbols = ["🍎","🍌","🍒","🍇","🍉","🍋","🍑","🥝"] * 2
random.shuffle(symbols)

buttons = []
first = None
second = None
turns = 0

def check_match(btn, symbol):
    global first, second, turns

    btn.config(text=symbol, state="disabled")

    if not first:
        first = (btn, symbol)
    else:
        second = (btn, symbol)
        root.after(500, compare_cards)

def compare_cards():
    global first, second, turns
    if first[1] != second[1]:
        first[0].config(text="", state="normal")
        second[0].config(text="", state="normal")
    turns += 1
    first = None
    second = None

# Create buttons (cards)
for i in range(4):
    for j in range(4):
        symbol = symbols.pop()
        btn = tk.Button(root, text="", width=6, height=3, command=partial(check_match, None, symbol))
        btn.grid(row=i, column=j, padx=5, pady=5)
        # Update the command with button reference
        btn.config(command=partial(check_match, btn, symbol))
        buttons.append(btn)

# Display turns
turn_label = tk.Label(root, text="Turns: 0")
turn_label.grid(row=4, column=0, columnspan=4, pady=10)

# Update turns label periodically
def update_turns():
    turn_label.config(text=f"Turns: {turns}")
    root.after(100, update_turns)

update_turns()
root.mainloop()
