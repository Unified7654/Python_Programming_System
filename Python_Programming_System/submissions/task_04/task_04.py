def clean_requirements(lines):
    if type(lines) != list:
        raise TypeError("Аргумент должен быть списком!")

    packages = {}

    for line in lines:
        if type(line) != str:
            raise TypeError("Должен быть строкой!")

        line = line.strip()
        if line == "" or line[0] == "#":
            continue
        if "==" not in line:
            continue

        parts = line.split("==")
        if len(parts) != 2:
            continue

        name = parts[0]
        version = parts[1]

        if not is_valid_name(name):
            continue
        if not is_valid_version(version):
            continue

        packages[name.lower()] = version

    result = []
    for name in sorted(packages):
        result.append(name + "==" + packages[name])

    return result


def is_valid_name(name):
    if name == "":
        return False
    for ch in name:
        if ch in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-":
            continue
        return False
    return True


def is_valid_version(version):
    if version == "":
        return False
    parts = version.split(".")
    for part in parts:
        if part == "":
            return False
        for ch in part:
            if ch not in "0123456789":
                return False
    return True

lines = [
    "Requests==2.25.1", "# comment", "requests==2.31.0",
    "flask>=2.0", "pytest==8.3.2", "",
]
assert clean_requirements(lines) == [
    "pytest==8.3.2", "requests==2.31.0",
]
assert clean_requirements([]) == []
assert lines[0] == "Requests==2.25.1"