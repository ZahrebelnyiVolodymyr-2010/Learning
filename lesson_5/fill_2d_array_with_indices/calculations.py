import array

def fill_2d_with_indices(matrix: list[array.array]) -> list[array.array]:
    result = [array.array('i', row) for row in matrix]
    value = 1
    for r in range(len(result)):
        for c in range(len(result[r])):
            result[r][c] = -value if r % 2 == 1 else value
            value += 1
    return result
