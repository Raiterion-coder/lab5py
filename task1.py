from pathlib import Path

UNITS = ['Б', 'КБ', 'МБ', 'ГБ', 'ТБ']


def human_size(nbytes: int) -> str:
    size = float(nbytes)
    unit = 0
    while unit < len(UNITS) - 1 and size > 1023:
        size /= 1024.0
        unit += 1
    return f"{round(size)}{UNITS[unit]}"


def main():
    cwd = Path('.')
    out_lines = []
    for p in sorted(cwd.iterdir()):
        if p.is_file():
            try:
                s = p.stat().st_size
            except OSError:
                continue
            out_lines.append(f"{p.name} {human_size(s)}")
    if out_lines:
        print("\n".join(out_lines))


if __name__ == '__main__':
    main()
