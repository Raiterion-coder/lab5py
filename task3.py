
import os
import sys
from pathlib import Path

UNITS = ['Б', 'КБ', 'МБ', 'ГБ', 'ТБ']

def human_size(nbytes: int) -> str:
    size = float(nbytes)
    unit = 0
    while unit < len(UNITS)-1 and size > 1023:
        size /= 1024.0
        unit += 1
    return f"{round(size)}{UNITS[unit]}"


def accumulate_sizes(root: Path):
    sizes = {}
    for dirpath, dirnames, filenames in os.walk(root):
        total = 0
        for f in filenames:
            try:
                p = Path(dirpath) / f
                total += p.stat().st_size
            except OSError:
                continue
        sizes[dirpath] = total
    for dirpath, dirnames, filenames in os.walk(root):
        for f in filenames:
            p = Path(dirpath) / f
            try:
                sizes[str(p)] = p.stat().st_size
            except OSError:
                continue
    dir_sizes = {}
    for path in list(sizes.keys()):
        if os.path.isfile(path):
            continue
        cum = 0
        for p, s in sizes.items():
            if os.path.isfile(p):
                if os.path.commonpath([str(path), p]) == str(path):
                    cum += s
        dir_sizes[path] = cum
    entries = []
    for p, s in sizes.items():
        if os.path.isfile(p):
            entries.append((os.path.relpath(p, start=root), s))
    for p, s in dir_sizes.items():
        entries.append((os.path.relpath(p, start=root), s))
    return entries


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')
    if not path.exists():
        print(f"Path '{path}' does not exist")
        return
    entries = accumulate_sizes(path)
    entries_sorted = sorted(entries, key=lambda x: x[1], reverse=True)
    for name, size in entries_sorted[:10]:
        print(f"{name:50} - {human_size(size)}")

if __name__ == '__main__':
    main()