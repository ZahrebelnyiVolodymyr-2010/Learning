import array
import random
from lesson_4.replace_evens_with_zeros.calculations import count_zeros, replace_evens_with_zeros

def run():
    print("\n--- Lesson 4, Task 4: Replace Even Numbers with Zeros ---")
    numbers = array.array('i')
    i = 0
    while i < 2000:
        numbers.append(random.randint(1, 1000))
        i += 1

    modified_numbers = replace_evens_with_zeros(numbers)
    print(count_zeros(modified_numbers))
