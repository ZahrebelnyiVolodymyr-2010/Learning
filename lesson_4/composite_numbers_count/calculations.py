import array
from lesson_4.prime_numbers_in_array.calculations import is_prime

def is_composite(num: int) -> bool:
    return num > 1 and not is_prime(num)

def count_composite_numbers(arr: array.array) -> int:
    count = 0
    for num in arr:
        if is_composite(num):
            count += 1
    return count
