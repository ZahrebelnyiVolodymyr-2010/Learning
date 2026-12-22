import array
import random
from app.utils import print_1d_array
from lesson_4.arithmetic_and_geometric_mean.calculations import (
    calculate_arithmetic_mean,
    calculate_geometric_mean,
)

def run():
    print("\n--- Lesson 4, Task 1: Arithmetic and Geometric Mean ---")
    numbers = array.array('i')
    for _ in range(400):
        numbers.append(random.randint(1, 10))

    arithmetic_mean = calculate_arithmetic_mean(numbers)
    geometric_mean = calculate_geometric_mean(numbers)

    print("Array values:")
    print_1d_array(numbers)
    print(f"Arithmetic mean: {arithmetic_mean:.4f}")
    print(f"Geometric mean: {geometric_mean:.4f}")
