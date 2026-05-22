# Random Number Guessing Game App (Python Tkinter)
import tkinter as tk
import random
from tkinter import messagebox

# Create random number
number = random.randint(1, 100)

# Function to check the guess
def check_guess():
    global number

    try:
        guess = int(entry.get())

        if guess < number:
            result_label.config(text="Too Low! 📉")
        elif guess > number:
            result_label.config(text="Too High! 📈")
        else:
            messagebox.showinfo("Winner", "🎉 Congratulations! You guessed correctly!")
            restart_game()

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")

# Restart the game
def restart_game():
    global number
    number = random.randint(1, 100)
    entry.delete(0, tk.END)
    result_label.config(text="New Game Started")

# Main window
root = tk.Tk()
root.title("Random Number Guessing Game")
root.geometry("450x350")
root.configure(bg="#87CEEB")

# Heading
heading = tk.Label(
    root,
    text="🎮 Guess The Number 🎮",
    font=("Arial", 20, "bold"),
    bg="#87CEEB",
    fg="black"
)
heading.pack(pady=20)

# Instruction
instruction = tk.Label(
    root,
    text="Guess a number between 1 and 100",
    font=("Arial", 12),
    bg="#87CEEB"
)
instruction.pack()

# Entry box
entry = tk.Entry(root, font=("Arial", 16), justify="center")
entry.pack(pady=15)

# Guess button
guess_button = tk.Button(
    root,
    text="Check Guess",
    font=("Arial", 12, "bold"),
    bg="green",
    fg="white",
    padx=10,
    pady=5,
    command=check_guess
)
guess_button.pack(pady=10)

# Result label
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold"),
    bg="#87CEEB"
)
result_label.pack(pady=15)

# Restart button
restart_button = tk.Button(
    root,
    text="Restart Game",
    font=("Arial", 12, "bold"),
    bg="blue",
    fg="white",
    padx=10,
    pady=5,
    command=restart_game
)
restart_button.pack(pady=10)

# Run the window
root.mainloop()
