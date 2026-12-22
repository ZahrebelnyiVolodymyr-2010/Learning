import array
import random
from lesson_4.composite_numbers_count.calculations import count_composite_numbers

def run():
    print("\n--- Lesson 4, Task 3: Composite Numbers Count ---")
    numbers = array.array('i')
    for _ in range(1000):
        numbers.append(random.randint(1, 1000))

    print(count_composite_numbers(numbers))
