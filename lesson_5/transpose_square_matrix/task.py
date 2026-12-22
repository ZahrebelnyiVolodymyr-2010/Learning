import array
import random
from app.utils import get_positive_int_input, print_2d_array
from lesson_5.transpose_square_matrix.calculations import transpose_square_matrix

def run():
    print("\n--- Lesson 5, Task 3: Transpose NxN 2D Array ---")
    n = get_positive_int_input("Enter matrix size N: ")
    matrix = [array.array('i', [random.randint(1, 99) for _ in range(n)]) for _ in range(n)]

    print("Original matrix:")
    print_2d_array(matrix)

    transposed = transpose_square_matrix(matrix)

    print("Transposed matrix:")
    print_2d_array(transposed)
