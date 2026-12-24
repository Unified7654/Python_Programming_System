def student_report(students):
    if type(students) != list:
        raise TypeError("Аргумент должен быть списком!")

    averages = {}
    best = None
    best_avg = None
    with_two = []

    for pair in students:
        name = pair[0]
        grades = pair[1]

        if type(name) != str:
            raise TypeError("Имя должно быть строкой!")
        if name == "":
            raise ValueError("Имя не может быть пустым!")

        if type(grades) != list:
            raise TypeError("Оценки должны быть списком!")
        if len(grades) == 0:
            raise ValueError("Список не может быть пустым!")

        total = 0
        has_two = False
        for g in grades:
            if type(g) != int or type(g) == bool:
                raise TypeError("Оценка должна быть целым!")
            if g < 2 or g > 5:
                raise ValueError("Оценка вне диапазона!")
            total = total + g
            if g == 2:
                has_two = True

        avg = round(total / len(grades), 2)
        averages[name] = avg

        if has_two:
            with_two.append(name)

        if best_avg is None or avg > best_avg:
            best_avg = avg
            best = name
    return {"averages": averages, "best": best, "with_two": with_two}

students = [("Света", [5, 4, 5]), ("Вася", [3, 4, 2]), ("Миша", [5, 5, 5])]
assert student_report(students) == {
    "averages": {"Света": 4.67, "Вася": 3.0, "Миша": 5.0},
    "best": "Миша",
    "with_two": ["Вася"],
}
assert student_report([]) == {
    "averages": {}, "best": None, "with_two": [],
}