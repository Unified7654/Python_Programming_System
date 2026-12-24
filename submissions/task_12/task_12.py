def analyze_clubs(first, second, roster):
    set_first = set(first)
    set_second = set(second)
    set_roster = set(roster)

    any_club = set_first | set_second
    both = set_first & set_second
    only_first = set_first - set_second
    none = set_roster - any_club

    return {
        "any": any_club,
        "both": both,
        "only_first": only_first,
        "none": none}

assert analyze_clubs(
    ["Аня", "Боря", "Аня"], ["Боря", "Вера"], ["Аня", "Боря", "Вера", "Глеб"]
) == {
    "any": {"Аня", "Боря", "Вера"},
    "both": {"Боря"},
    "only_first": {"Аня"},
    "none": {"Глеб"},
}
assert analyze_clubs([], [], []) == {
    "any": set(), "both": set(), "only_first": set(), "none": set(),
}