def bin_to_dec(bin_str: str) -> int:
    if type(bin_str) != str:
        raise TypeError("Аргумент должен быть строкой!")
    if bin_str == "":
        raise ValueError("Пустая строка!")
    
    value = 0
    for i in bin_str:
        if i == "0":
            bit = 0
        elif i == "1":
            bit = 1
        else:
            raise ValueError("Недопустимый символ: " + i)
        value = value * 2 + bit
    
    return value

assert bin_to_dec("0") == 0
assert bin_to_dec("00010101") == 21
assert bin_to_dec("11111111") == 255