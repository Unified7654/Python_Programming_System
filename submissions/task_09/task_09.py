class AppError(Exception):
    pass
class ValidationError(AppError):
    pass
class DataFormatError(AppError):
    pass

def parse_grade(value):
    if type(value) == bool:
        raise DataFormatError("Неверный формат оценки")

    if type(value) == int:
        number = value
    elif type(value) == str:
        try:
            number = int(value)
        except ValueError:
            raise DataFormatError("Неверный формат оценки") from ValueError
    else:
        raise DataFormatError("Неверный формат оценки")

    if number < 1 or number > 5:
        raise ValidationError("Оценка вне диапазона")
    return number

assert parse_grade("5") == 5
assert parse_grade(1) == 1