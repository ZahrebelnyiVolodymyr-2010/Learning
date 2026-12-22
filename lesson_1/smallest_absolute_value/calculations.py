def find_min_abs(a: float, b: float, c: float) -> tuple[float, float]:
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

    return min_val, min_abs
