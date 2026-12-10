import random
import string

print("https://github.com")

MAX_INT = 2147483647


def get_float_input(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt).replace(',', '.'))
        except ValueError:
            print("Error! Please enter a valid number. Previous data has been saved.")


def get_int_input(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Error! Please enter an integer.")


def remove_spaces(text: str) -> str:
    return text.replace(" ", "")


def lesson_1_task_2():
    print("\n--- Lesson 1, Task 2: Triangle Area ---")
    print("Enter the coordinates of the triangle's vertices:")
    x1 = get_float_input("x1: ")
    y1 = get_float_input("y1: ")
    x2 = get_float_input("x2: ")
    y2 = get_float_input("y2: ")
    x3 = get_float_input("x3: ")
    y3 = get_float_input("y3: ")

    area = 0.5 * abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    if area == 0:
        print("The points are collinear; such a triangle does not exist (area = 0).")
    else:
        print(f"The area of the triangle is: {area:.2f}")


def lesson_1_task_3():
    print("\n--- Lesson 1, Task 3: Even or Odd Check ---")
    number = get_int_input("Enter an integer to check: ")
    if number % 2 == 0:
        print(f"The number {number} is even.")
    else:
        print(f"The number {number} is odd.")


def lesson_1_task_4():
    print("\n--- Lesson 1, Task 4: Smallest Absolute Value ---")
    print("Enter three floating-point numbers:")
    a = get_float_input("First number: ")
    b = get_float_input("Second number: ")
    c = get_float_input("Third number: ")

    abs_a = a if a >= 0 else -a
    abs_b = b if b >= 0 else -b
    abs_c = c if c >= 0 else -c

    min_val = a
    min_abs = abs_a

    if abs_b < min_abs:
        min_abs = abs_b
        min_val = b

    if abs_c < min_abs:
        min_abs = abs_c
        min_val = c

    print(f"Out of ({a}, {b}, {c}), the number with the smallest absolute value is: {min_val} (abs = {min_abs})")


def lesson_2_task_1():
    print("\n--- Lesson 2, Task 1: Palindrome Check ---")
    raw_text = input("Enter a string: ")
    no_spaces = remove_spaces(raw_text)
    letters_only = "".join(ch for ch in no_spaces if ch.isalpha()).lower()

    if letters_only and letters_only == letters_only[::-1]:
        print("The string is a palindrome.")
    else:
        print("The string is not a palindrome.")


def lesson_2_task_2():
    print("\n--- Lesson 2, Task 2: Word Count ---")
    text = input("Enter a string of words separated by spaces: ")
    words = [
        word for word in (token.strip(string.punctuation) for token in text.split())
        if any(ch.isalpha() for ch in word)
    ]
    print(f"Number of words in the string: {len(words)}")


def lesson_2_task_3():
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


def lesson_1_menu():
    while True:
        print("\n=== Lesson 1: Select a Task ===")
        print("2 - Triangle area by coordinates")
        print("3 - Check if a number is even or odd")
        print("4 - Smallest absolute value of three numbers")
        print("0 - Back to lesson selection")

        task = input("Enter task number: ").strip()

        if task == "2":
            lesson_1_task_2()
        elif task == "3":
            lesson_1_task_3()
        elif task == "4":
            lesson_1_task_4()
        elif task == "0":
            break
        else:
            print("Invalid task number. Please try again.")


def lesson_2_menu():
    while True:
        print("\n=== Lesson 2: Select a Task ===")
        print("1 - Remove spaces and check for palindrome")
        print("2 - Count words in a string")
        print("3 - 'Guess the Number' game")
        print("0 - Back to lesson selection")

        task = input("Enter task number: ").strip()

        if task == "1":
            lesson_2_task_1()
        elif task == "2":
            lesson_2_task_2()
        elif task == "3":
            lesson_2_task_3()
        elif task == "0":
            break
        else:
            print("Invalid task number. Please try again.")


def main_menu():
    while True:
        print("\n==============================")
        print("Select a lesson:")
        print("1 - Lesson 1 (Methods and Basic Algorithms)")
        print("2 - Lesson 2 (Strings and Loops)")
        print("0 - Exit")

        lesson = input("Enter lesson number: ").strip()

        if lesson == "1":
            lesson_1_menu()
        elif lesson == "2":
            lesson_2_menu()
        elif lesson == "0":
            print("Program finished.")
            break
        else:
            print("Invalid lesson number. Please try again.")


if __name__ == "__main__":
    main_menu()
