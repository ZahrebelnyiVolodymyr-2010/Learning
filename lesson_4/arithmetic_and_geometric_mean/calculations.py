import array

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
