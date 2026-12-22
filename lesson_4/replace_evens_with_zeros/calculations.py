import array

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
