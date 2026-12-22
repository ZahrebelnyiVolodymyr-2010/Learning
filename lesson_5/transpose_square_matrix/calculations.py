import array

def transpose_square_matrix(matrix: list[array.array]) -> list[array.array]:
    n = len(matrix)
    result = [array.array('i', [0] * n) for _ in range(n)]
    for r in range(n):
        for c in range(n):
            result[c][r] = matrix[r][c]
    return result
