import array

def remove_element_at(arr: array.array, k: int) -> array.array:
    result = array.array('i', [0] * (len(arr) - 1))
    for i in range(k):
        result[i] = arr[i]
    for i in range(k + 1, len(arr)):
        result[i - 1] = arr[i]
    return result
