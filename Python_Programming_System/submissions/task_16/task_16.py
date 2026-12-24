from pathlib import Path

def folder_size(path):
    p = Path(path)

    if not p.exists():
        raise FileNotFoundError("Путь не существует")
    if not p.is_dir():
        raise NotADirectoryError("Это не каталог")
    count = 0
    total = 0
    for item in p.iterdir():
        if item.is_file():
            count = count + 1
            total = total + item.stat().st_size
    return (count, total)
