def roman_list(text: str) -> list[int]:
    if type(text) != str:
        raise TypeError("Аргумент должен быть строкой!")

    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    result = []
    chislo = 0
    pred = 0

    for ch in text:
        if ch == "!":
            if chislo != 0 or pred != 0:
                result.append(chislo)
            chislo = 0
            pred = 0
        else:
            if ch not in values:
                raise ValueError("Неизвестный символ: " + ch)
            val = values[ch]
            if pred < val:
                chislo = chislo - 2 * pred + val
            else:
                chislo = chislo + val
            pred = val

    if chislo != 0 or pred != 0:
        result.append(chislo)
    return result

assert roman_list("XIII!II!MCMXCIV") == [13, 2, 1994]
assert roman_list("X!!V") == [10, 5]
assert roman_list("") == []
assert roman_list("!!!") == []