def binary_search(nums, target):
    if type(nums) != list:
        raise TypeError("Аргумент должен быть списком")
    left = 0
    right = len(nums) - 1
    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

assert binary_search([1, 3, 5, 7, 9], 7) == 3
assert binary_search([1, 3, 5, 7, 9], 2) == -1
assert binary_search([], 1) == -1