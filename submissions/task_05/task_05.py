def check_p(p):
    if type(p) != str:
        raise TypeError("Аргумент должен быть строкой!")

    errors = []

    if len(p) < 8:
        errors.append("too_short")

    has_digit = False
    has_upper = False
    has_lower = False

    for i in p:
        if i in "0123456789":
            has_digit = True
        elif i in "abcdefghijklmnopqrstuvwxyz":
            has_lower = True
        elif i in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            has_upper = True

    if not has_digit:
        errors.append("no_digit")
    if not has_upper:
        errors.append("no_upper")
    if not has_lower:
        errors.append("no_lower")
    return errors

assert check_p("Abc12345") == []
assert check_p("abc") == ["too_short", "no_digit", "no_upper"]
assert check_p("") == [
    "too_short", "no_digit", "no_upper", "no_lower",
]