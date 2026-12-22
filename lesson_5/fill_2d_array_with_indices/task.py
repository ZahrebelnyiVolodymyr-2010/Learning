import array
from app.utils import get_positive_int_input, print_2d_array
from lesson_5.fill_2d_array_with_indices.calculations import fill_2d_with_indices

def run():
    print("\n--- Lesson 5, Task 1: Fill 2D Array with Alternating Signs ---")
    rows = get_positive_int_input("Enter number of rows: ")
    cols = get_positive_int_input("Enter number of columns: ")

    empty_matrix = [array.array('i', [0] * cols) for _ in range(rows)]
    filled_matrix = fill_2d_with_indices(empty_matrix)

    print("Array after filling:")
    print_2d_array(filled_matrix)
