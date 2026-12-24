def find_duplicate(nums):
    if type(nums) != list:
        raise TypeError("Аргумент должен быть списком!")
    if len(nums) < 2:
        raise ValueError("Слишком короткий список!")

    n = len(nums) - 1
    for x in nums:
        if type(x) != int or x < 1 or x > n:
            raise ValueError("Элемент вне диапазона!")

    slow = nums[0]
    fast = nums[0]

    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break

    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow

assert find_duplicate([1, 3, 4, 2, 2]) == 2
assert find_duplicate([3, 1, 3, 2]) == 3
assert find_duplicate([2, 2, 2, 2]) == 2