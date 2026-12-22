import array
import math

def is_prime(num: int) -> bool:
    if num < 2:
        return False
    for i in range(2, math.isqrt(num) + 1):
        if num % i == 0:
            return False
    return True

def get_prime_numbers(arr: array.array) -> array.array:
    primes = array.array('i')
    for num in arr:
        if is_prime(num):
            primes.append(num)
    return primes
