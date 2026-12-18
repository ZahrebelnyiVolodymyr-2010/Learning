import array
import math
import random
import string

print("https://github.com/ZahrebelnyiVolodymyr-2010/Learning")

MAX_INT = 2147483647


def main_menu():
    while True:
        print("\n==============================")
        print("Select a lesson:")
        print("1 - Lesson 1 (Methods and Basic Algorithms)")
        print("2 - Lesson 2 (Strings and Loops)")
        print("4 - Lesson 4 (Array Module)")
        print("5 - Lesson 5 (2D Arrays and Array Operations)")
        print("0 - Exit")

        lesson = input("Enter lesson number: ").strip()

        if lesson == "1":
            lesson_1_menu()
        elif lesson == "2":
            lesson_2_menu()
        elif lesson == "4":
            lesson_4_menu()
        elif lesson == "5":
            lesson_5_menu()
        elif lesson == "0":
            print("Program finished.")
            break
        else:
            print("Invalid lesson number. Please try again.")


def lesson_1_menu():
    while True:
        print("\n=== Lesson 1: Select a Task ===")
        print("2 - Triangle area by coordinates")
        print("3 - Check if a number is even or odd")
        print("4 - Smallest absolute value of three numbers")
        print("0 - Back to lesson selection")

        task = input("Enter task number: ").strip()

        if task == "2":
            lesson_1_task_2()
        elif task == "3":
            lesson_1_task_3()
        elif task == "4":
            lesson_1_task_4()
        elif task == "0":
            break
        else:
            print("Invalid task number. Please try again.")


def lesson_2_menu():
    while True:
        print("\n=== Lesson 2: Select a Task ===")
        print("1 - Remove spaces and check for palindrome")
        print("2 - Count words in a string")
        print("3 - 'Guess the Number' game")
        print("0 - Back to lesson selection")

        task = input("Enter task number: ").strip()

        if task == "1":
            lesson_2_task_1()
        elif task == "2":
            lesson_2_task_2()
        elif task == "3":
            lesson_2_task_3()
        elif task == "0":
            break
        else:
            print("Invalid task number. Please try again.")


def lesson_4_menu():
    while True:
        print("\n=== Lesson 4: Select a Task ===")
        print("1 - Arithmetic and geometric mean (400 elements)")
        print("2 - Prime numbers in array (1000 elements)")
        print("3 - Composite numbers count (1000 elements)")
        print("4 - Replace even numbers with zeros (2000 elements)")
        print("0 - Back to lesson selection")

        task = input("Enter task number: ").strip()

        if task == "1":
            lesson_4_task_1()
        elif task == "2":
            lesson_4_task_2()
        elif task == "3":
            lesson_4_task_3()
        elif task == "4":
            lesson_4_task_4()
        elif task == "0":
            break
        else:
            print("Invalid task number. Please try again.")


def lesson_5_menu():
    while True:
        print("\n=== Lesson 5: Select a Task ===")
        print("1 - Fill 2D array with index values (alternating signs)")
        print("2 - Check if array is sorted in non-increasing order")
        print("3 - Transpose NxN 2D array")
        print("4 - Delete k-th element with left shift")
        print("0 - Back to lesson selection")

        task = input("Enter task number: ").strip()

        if task == "1":
            lesson_5_task_1()
        elif task == "2":
            lesson_5_task_2()
        elif task == "3":
            lesson_5_task_3()
        elif task == "4":
            lesson_5_task_4()
        elif task == "0":
            break
        else:
            print("Invalid task number. Please try again.")


def lesson_1_task_2():
    print("\n--- Lesson 1, Task 2: Triangle Area ---")
    print("Enter the coordinates of the triangle's vertices:")
    x1 = get_float_input("x1: ")
    y1 = get_float_input("y1: ")
    x2 = get_float_input("x2: ")
    y2 = get_float_input("y2: ")
    x3 = get_float_input("x3: ")
    y3 = get_float_input("y3: ")

    area = 0.5 * abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    if area == 0:
        print("The points are collinear; such a triangle does not exist (area = 0).")
    else:
        print(f"The area of the triangle is: {area:.2f}")


def lesson_1_task_3():
    print("\n--- Lesson 1, Task 3: Even or Odd Check ---")
    number = get_int_input("Enter an integer to check: ")
    if number % 2 == 0:
        print(f"The number {number} is even.")
    else:
        print(f"The number {number} is odd.")


def lesson_1_task_4():
    print("\n--- Lesson 1, Task 4: Smallest Absolute Value ---")
    print("Enter three floating-point numbers:")
    a = get_float_input("First number: ")
    b = get_float_input("Second number: ")
    c = get_float_input("Third number: ")

    abs_a = a if a >= 0 else -a
    abs_b = b if b >= 0 else -b
    abs_c = c if c >= 0 else -c

    min_val = a
    min_abs = abs_a

    if abs_b < min_abs:
        min_abs = abs_b
        min_val = b

    if abs_c < min_abs:
        min_abs = abs_c
        min_val = c

    print(f"Out of ({a}, {b}, {c}), the number with the smallest absolute value is: {min_val} (abs = {min_abs})")


def lesson_2_task_1():
    print("\n--- Lesson 2, Task 1: Palindrome Check ---")
    raw_text = input("Enter a string: ")
    no_spaces = remove_spaces(raw_text)
    letters_only = "".join(ch for ch in no_spaces if ch.isalpha()).lower()

    if letters_only and letters_only == letters_only[::-1]:
        print("The string is a palindrome.")
    else:
        print("The string is not a palindrome.")


def remove_spaces(text: str) -> str:
    return text.replace(" ", "")


def lesson_2_task_2():
    print("\n--- Lesson 2, Task 2: Word Count ---")
    text = input("Enter a string of words separated by spaces: ")
    words = [
        word for word in (token.strip(string.punctuation) for token in text.split())
        if any(ch.isalpha() for ch in word)
    ]
    print(f"Number of words in the string: {len(words)}")


def lesson_2_task_3():
    print("\n--- Lesson 2, Task 3: Guess the Number ---")
    secret = random.randint(1, MAX_INT)
    guess = 0
    print(f"The computer has chosen an integer between 1 and {MAX_INT}. Try to guess it!")

    while secret != guess:
        guess = get_int_input("Enter your guess: ")
        if guess > secret:
            print("Too high")
        elif guess < secret:
            print("Too low")
        else:
            print("Guessed!")


def lesson_4_task_1():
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


def calculate_arithmetic_mean(arr: array.array) -> float:
    total = 0
    for num in arr:
        total += num
    return total / len(arr)


def calculate_geometric_mean(arr: array.array) -> float:
    product = 1
    for num in arr:
        product *= num
    return product ** (1 / len(arr))


def lesson_4_task_2():
    print("\n--- Lesson 4, Task 2: Prime Numbers in Array ---")
    numbers = array.array('i')
    i = 0
    while i < 1000:
        numbers.append(random.randint(1, 1000))
        i += 1

    primes = get_prime_numbers(numbers)
    print("Prime numbers in the array:")
    print_1d_array(primes)


def get_prime_numbers(arr: array.array) -> array.array:
    primes = array.array('i')
    for num in arr:
        if is_prime(num):
            primes.append(num)
    return primes


def is_prime(num: int) -> bool:
    if num < 2:
        return False
    for i in range(2, math.isqrt(num) + 1):
        if num % i == 0:
            return False
    return True


def lesson_4_task_3():
    print("\n--- Lesson 4, Task 3: Composite Numbers Count ---")
    numbers = array.array('i')
    for _ in range(1000):
        numbers.append(random.randint(1, 1000))

    composite_count = count_composite_numbers(numbers)
    print(composite_count)


def count_composite_numbers(arr: array.array) -> int:
    count = 0
    for num in arr:
        if is_composite(num):
            count += 1
    return count


def is_composite(num: int) -> bool:
    return num > 1 and not is_prime(num)


def lesson_4_task_4():
    print("\n--- Lesson 4, Task 4: Replace Even Numbers with Zeros ---")
    numbers = array.array('i')
    i = 0
    while i < 2000:
        numbers.append(random.randint(1, 1000))
        i += 1

    modified_numbers = replace_evens_with_zeros(numbers)
    zero_count = count_zeros(modified_numbers)
    print(zero_count)


def replace_evens_with_zeros(arr: array.array) -> array.array:
    result = array.array(arr.typecode, arr)
    for i in range(len(result)):
        if result[i] % 2 == 0:
            result[i] = 0
    return result


def count_zeros(arr: array.array) -> int:
    count = 0
    for num in arr:
        if num == 0:
            count += 1
    return count


def lesson_5_task_1():
    print("\n--- Lesson 5, Task 1: Fill 2D Array with Alternating Signs ---")
    rows = get_positive_int_input("Enter number of rows: ")
    cols = get_positive_int_input("Enter number of columns: ")

    empty_matrix = [array.array('i', [0] * cols) for _ in range(rows)]
    filled_matrix = fill_2d_with_indices(empty_matrix)

    print("Array after filling:")
    print_2d_array(filled_matrix)


def fill_2d_with_indices(matrix: list[array.array]) -> list[array.array]:
    result = [array.array('i', row) for row in matrix]
    value = 1
    for r in range(len(result)):
        for c in range(len(result[r])):
            result[r][c] = -value if r % 2 == 1 else value
            value += 1
    return result
    def lesson_5_task_2():
    print("\n--- Lesson 5, Task 2: Check Non-Increasing Order ---")
    size = get_positive_int_input("Enter array size: ")
    numbers = array.array('i')
    for i in range(size):
        numbers.append(get_int_input(f"Element [{i}]: "))

    print("Array before check:")
    print_1d_array(numbers)

    result = is_non_increasing(numbers)
    print(f"Is non-increasing: {result}")


def is_non_increasing(arr: array.array) -> bool:
    for i in range(1, len(arr)):
        if arr[i] > arr[i - 1]:
            return False
    return True


def lesson_5_task_3():
    print("\n--- Lesson 5, Task 3: Transpose NxN 2D Array ---")
    n = get_positive_int_input("Enter matrix size N: ")
    matrix = [array.array('i', [random.randint(1, 99) for _ in range(n)]) for _ in range(n)]

    print("Original matrix:")
    print_2d_array(matrix)

    transposed = transpose_square_matrix(matrix)

    print("Transposed matrix:")
    print_2d_array(transposed)


def transpose_square_matrix(matrix: list[array.array]) -> list[array.array]:
    n = len(matrix)
    result = [array.array('i', [0] * n) for _ in range(n)]
    for r in range(n):
        for c in range(n):
            result[c][r] = matrix[r][c]
    return result


def lesson_5_task_4():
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


def remove_element_at(arr: array.array, k: int) -> array.array:
    result = array.array('i', [0] * (len(arr) - 1))
    for i in range(k):
        result[i] = arr[i]
    for i in range(k + 1, len(arr)):
        result[i - 1] = arr[i]
    return result


def get_float_input(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt).replace(',', '.'))
        except ValueError:
            print("Error! Please enter a valid number. Previous data has been saved.")


def get_int_input(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Error! Please enter an integer.")


def get_positive_int_input(prompt: str) -> int:
    while True:
        value = get_int_input(prompt)
        if value > 0:
            return value
        print("Error! Please enter a positive integer.")


def print_1d_array(arr: array.array):
    print(" ".join(str(x) for x in arr))


def print_2d_array(matrix: list[array.array]):
    for row in matrix:
        print(" ".join(f"{x:4d}" for x in row))


if __name__ == "__main__":
    main_menu()



