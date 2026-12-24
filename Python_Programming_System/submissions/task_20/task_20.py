def insertion_sort(nums):
    result = []
    for x in nums:
        result.append(x)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j = j - 1
        result[j + 1] = key
    return result

values = [5, 2, 4, 2, -1]
result = insertion_sort(values)
assert result == [-1, 2, 2, 4, 5]
assert values == [5, 2, 4, 2, -1]
assert insertion_sort([]) == []