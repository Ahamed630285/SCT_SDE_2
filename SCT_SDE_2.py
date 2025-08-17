import tkinter as tk
import random

# Function to start/restart the game
def start_game():
    global secret_number, attempts
    secret_number = random.randint(1, 100)
    attempts = 0
    result_label.config(text="Guess a number between 1 and 100!", fg="white")
    guess_entry.delete(0, tk.END)
    guess_entry.config(state="normal")
    submit_btn.config(state="normal")

# Function to check the guess
def check_guess():
    global attempts
    try:
        guess = int(guess_entry.get())
    except ValueError:
        result_label.config(text="Please enter a valid number!", fg="orange")
        return

    attempts += 1

    if guess < secret_number:
        result_label.config(text="Too Low! Try Again.", fg="lightblue")
    elif guess > secret_number:
        result_label.config(text="Too High! Try Again.", fg="lightpink")
    else:
        result_label.config(text=f"🎉 Correct! You guessed it in {attempts} tries!", fg="lightgreen")
        guess_entry.config(state="disabled")
        submit_btn.config(state="disabled")

    guess_entry.delete(0, tk.END)

# Main window
root = tk.Tk()
root.title("🎯 Fancy Guess the Number Game 🎯")
root.geometry("400x300")
root.config(bg="#222831")

# Title label
title_label = tk.Label(root, text="Guess the Number!", font=("Arial", 18, "bold"), bg="#222831", fg="#FFD369")
title_label.pack(pady=10)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 12), bg="#222831", fg="white")
result_label.pack(pady=10)

# Guess entry
guess_entry = tk.Entry(root, font=("Arial", 14), justify="center", width=10)
guess_entry.pack(pady=5)

# Submit button
submit_btn = tk.Button(root, text="Submit Guess", font=("Arial", 12, "bold"), bg="#FFD369", fg="#222831", command=check_guess)
submit_btn.pack(pady=5)

# Restart button
restart_btn = tk.Button(root, text="Restart Game", font=("Arial", 12, "bold"), bg="#00ADB5", fg="white", command=start_game)
restart_btn.pack(pady=5)

# Start game initially
start_game()

root.mainloop()