import array
from app.utils import get_int_input, get_positive_int_input, print_1d_array
from lesson_5.check_non_increasing_order.calculations import is_non_increasing

def run():
    print("\n--- Lesson 5, Task 2: Check Non-Increasing Order ---")
    size = get_positive_int_input("Enter array size: ")
    numbers = array.array('i')
    for i in range(size):
        numbers.append(get_int_input(f"Element [{i}]: "))

    print("Array before check:")
    print_1d_array(numbers)

    result = is_non_increasing(numbers)
    print(f"Is non-increasing: {result}")
