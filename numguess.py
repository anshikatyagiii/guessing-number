from tkinter import *
import random

root = Tk()
root.title("Number Guessing Game")
root.geometry("400x300")

number = random.randint(1, 100)
attempts = 0


def check_guess():
    global attempts

    try:
        guess = int(entry.get())
        attempts += 1

        if guess < number:
            result_label.config(text="Too Low!")

        elif guess > number:
            result_label.config(text="Too High!")

        else:
            result_label.config(
                text=f"Correct! You won in {attempts} attempts."
            )

    except ValueError:
        result_label.config(text="Enter a valid number")


heading = Label(
    root,
    text="Number Guessing Game",
    font=("Arial", 16, "bold")
)
heading.pack(pady=15)

instruction = Label(
    root,
    text="Guess a number between 1 and 100"
)
instruction.pack()

entry = Entry(root, font=("Arial", 14))
entry.pack(pady=10)

guess_button = Button(
    root,
    text="Check Guess",
    command=check_guess
)
guess_button.pack()

result_label = Label(
    root,
    text="",
    font=("Arial", 12)
)
result_label.pack(pady=20)

root.mainloop()