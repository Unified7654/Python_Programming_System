def iter_valid_rows(lines):
    for line in lines:
        if type(line) != str:
            continue
        parts = line.split(";")
        if len(parts) != 2:
            continue
        name = parts[0].strip()
        grade_text = parts[1].strip()
        if name == "":
            continue
        if not grade_text.isdigit():
            continue
        grade = int(grade_text)
        if grade < 1 or grade > 5:
            continue
        yield (name, grade)

rows = [" Аня ; 5 ", "битая", "Петя;x", "Оля;7", "Вася;4"]
assert list(iter_valid_rows(rows)) == [("Аня", 5), ("Вася", 4)]
assert list(iter_valid_rows([])) == []