def read_number(text):
    try:
        if type(text) == bool:
            raise TypeError("bool не принимается")
        number = int(text)
    except (TypeError, ValueError):
        print("ошибка")
        return None
    else:
        print("успех")
        return number
    finally:
        print("готово")

assert read_number("12") == 12
# stdout:
# успех
# готово
assert read_number(" 7 ") == 7
assert read_number("abc") is None
# stdout:
# ошибка
# готово
assert read_number(None) is None