def fizzbuzz(n):
    if type(n) != int:
        raise TypeError("n должен быть целым!")
    if n < 0:
        raise ValueError("n не может быть отрицательным!")

    result = []

    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result

assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
assert fizzbuzz(15)[-2:] == ["14", "FizzBuzz"]
assert fizzbuzz(0) == []