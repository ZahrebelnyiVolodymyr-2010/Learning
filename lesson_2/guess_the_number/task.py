import random
from app.utils import MAX_INT, get_int_input

def run():
    print("\n--- Lesson 2, Task 3: Guess the Number ---")
    secret = random.randint(1, MAX_INT)
    guess = 0
    print(f"The computer has chosen an integer between 1 and {MAX_INT}. Try to guess it!")

    while secret != guess:
        guess = get_int_input("Enter your guess: ")
        if guess > secret:
            print("Too high")
        elif guess < secret:
            print("Too low")
        else:
            print("Guessed!")
