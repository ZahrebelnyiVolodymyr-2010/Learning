import array
import random
from app.utils import print_1d_array
from lesson_4.prime_numbers_in_array.calculations import get_prime_numbers

def run():
    print("\n--- Lesson 4, Task 2: Prime Numbers in Array ---")
    numbers = array.array('i')
    i = 0
    while i < 1000:
        numbers.append(random.randint(1, 1000))
        i += 1

    primes = get_prime_numbers(numbers)
    print("Prime numbers in the array:")
    print_1d_array(primes)
