import array
import random
from app.utils import get_int_input, get_positive_int_input, print_1d_array
from lesson_5.remove_kth_element.calculations import remove_element_at

def run():
    print("\n--- Lesson 5, Task 4: Remove k-th Element with Left Shift ---")
    size = get_positive_int_input("Enter array size: ")
    numbers = array.array('i', [random.randint(1, 99) for _ in range(size)])

    print("Original array:")
    print_1d_array(numbers)

    while True:
        k = get_int_input(f"Enter index k to remove (0 to {size - 1}): ")
        if 0 <= k < size:
            break
        print(f"Error! Index must be between 0 and {size - 1}.")

    updated_array = remove_element_at(numbers, k)

    print("Array after removal:")
    print_1d_array(updated_array)
