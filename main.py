"""Python Number Guessing Game.

A teaching project: the computer picks a secret random number
between 1 and 10, and the player keeps guessing until correct.
"""

import random


def play_game():
    secret = random.randint(1, 10)
    attempts = 0

    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 10.")

    while True:
        guess_text = input("Enter your guess: ")

        try:
            guess = int(guess_text)
        except ValueError:
            print("Please enter a whole number.")
            continue

        attempts += 1

        if guess < secret:
            print("Too low! Try again.")
        elif guess > secret:
            print("Too high! Try again.")
        else:
            print(f"Correct! The number was {secret}.")
            print(f"You guessed it in {attempts} attempt(s).")
            break


if __name__ == "__main__":
    play_game()
