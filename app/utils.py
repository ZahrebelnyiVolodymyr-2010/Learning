import array

MAX_INT = 2147483647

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
