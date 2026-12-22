import array

def is_non_increasing(arr: array.array) -> bool:
    for i in range(1, len(arr)):
        if arr[i] > arr[i - 1]:
            return False
    return True
