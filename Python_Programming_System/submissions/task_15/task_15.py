def flatten(items):
    if type(items) != list:
        raise TypeError("Аргумент должен быть списком")

    result = []

    for item in items:
        if type(item) == list:
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

assert flatten([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]
assert flatten([1, ["ab", (2, 3), []]]) == [1, "ab", (2, 3)]
assert flatten([]) == []