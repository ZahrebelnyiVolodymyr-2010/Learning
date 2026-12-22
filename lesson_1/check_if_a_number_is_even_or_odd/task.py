from app.utils import get_int_input
from lesson_1.check_if_a_number_is_even_or_odd.calculations import is_even

def run():
    print("\n--- Lesson 1, Task 3: Even or Odd Check ---")
    number = get_int_input("Enter an integer to check: ")
    if is_even(number):
        print(f"The number {number} is even.")
    else:
        print(f"The number {number} is odd.")
