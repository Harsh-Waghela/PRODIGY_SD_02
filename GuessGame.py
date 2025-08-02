import tkinter as tk
from tkinter import messagebox
import random

def check_guess():
    """
    This function is called when the user clicks the "Guess" button.
    It checks if the user's guess is correct, too high, or too low.
    """
    global attempts # Declare that we're using the global attempts variable
    attempts += 1

    try:
        guess = int(guess_entry.get())

        if not (1 <= guess <= 100):
            messagebox.showwarning("Invalid Input", "Please enter a number between 1 and 100.")
            return

        if guess < secret_number:
            # Change text and foreground color
            result_label.config(text="Too low! Try again.", fg="red", bg="#5854CD")
        elif guess > secret_number:
            # Change text and foreground color
            result_label.config(text="Too high! Try again.", fg="red", bg="#5854CD")
        else:
            # Change text, font, foreground, and background color
            result_label.config(text=f"Correct! The number was {secret_number}.", font=("Helvetica", 18, "bold"), fg="#8BA614", bg="#5854CD")
            guess_button.config(state=tk.DISABLED)
            guess_entry.config(state=tk.DISABLED)
            message = f"You've guessed the number in {attempts} attempts!"
            messagebox.showinfo("Congratulations!", message)

    except ValueError:
        messagebox.showwarning("Invalid Input", "Please enter a valid number.")

def reset_game():
    
    global secret_number
    # Fix 1: Reset the attempts counter
    global attempts
    attempts = 0
    
    secret_number = random.randint(1, 100)
    
    # Fix 2: Reset the background color of the result label
    result_label.config(text="Guess a number between 1 and 100.", fg="black", bg="#5854CD")
    
    guess_entry.delete(0, tk.END)
    guess_button.config(state=tk.NORMAL)
    guess_entry.config(state=tk.NORMAL)

root = tk.Tk()
root.title("Guess The Number")
root.geometry("400x400")
root.resizable(False, False)
root.config(bg="#3ACCB4")

# Set up the secret number
secret_number = random.randint(1, 100)
# Fix 3: Initialize the global attempts counter
attempts = 0

# --- Create and place widgets ---
# Frame to hold all the content
main_frame = tk.Frame(root, bg="#3ACCB4",padx=20, pady=20)
main_frame.pack(expand=True)

# Title label
title_label = tk.Label(main_frame, text="Guess The Number!", font=("Helvetica", 18, "bold"), bg="#C4AE4E")
title_label.pack(pady=(0, 10))

# Instruction label
instruction_label = tk.Label(main_frame, text="I'm thinking of a number between 1 and 100.", font=("Helvetica", 12), bg="#C4AE4E")
instruction_label.pack()

# Entry field for the user's guess
guess_entry = tk.Entry(main_frame, width=10, font=("Helvetica", 14), bg="#94CD54", justify='center')
guess_entry.pack(pady=10)
# Bind the Enter key to the check_guess function for convenience
guess_entry.bind("<Return>", lambda event: check_guess())

# Guess button
guess_button = tk.Button(main_frame, text="Guess", command=check_guess, font=("Helvetica", 12), bg="#4CAF50", fg="white")
guess_button.pack(pady=(2, 10))

# Label to show the result (too high, too low, or correct)
# Fix 4: The initial text and color should be set here, but the background is fixed to the initial state
result_label = tk.Label(main_frame, text="Good luck!", font=("Helvetica", 12), bg="#5854CD")
result_label.pack()

# Reset button
reset_button = tk.Button(main_frame, text="Reset Game", command=reset_game, font=("Helvetica", 10), bg="#f44336", fg="white")
reset_button.pack(pady=(2,10))

# --- Start the main loop ---
root.mainloop()