from app.utils import get_float_input
from lesson_1.smallest_absolute_value.calculations import find_min_abs

def run():
    print("\n--- Lesson 1, Task 4: Smallest Absolute Value ---")
    print("Enter three floating-point numbers:")
    a = get_float_input("First number: ")
    b = get_float_input("Second number: ")
    c = get_float_input("Third number: ")

    min_val, min_abs = find_min_abs(a, b, c)
    print(f"Out of ({a}, {b}, {c}), the number with the smallest absolute value is: {min_val} (abs = {min_abs})")
