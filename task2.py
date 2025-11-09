import zipfile
from pathlib import PurePosixPath

UNITS = ['Б', 'КБ', 'МБ', 'ГБ', 'ТБ']


def human_size(nbytes: int) -> str:
    size = float(nbytes)
    unit = 0
    while unit < len(UNITS) - 1 and size > 1023:
        size /= 1024.0
        unit += 1
    return f"{round(size)}{UNITS[unit]}"


def build_tree(infolist):
    tree = {}
    for info in infolist:
        path = PurePosixPath(info.filename)
        parts = path.parts
        node = tree
        for i, part in enumerate(parts):
            if part == '':
                continue
            if i == len(parts) - 1 and not info.is_dir():
                node.setdefault(part, (info.file_size, None))
            else:
                node = node.setdefault(part, {})
    return tree


def print_tree(node, indent=0):
    if isinstance(node, tuple):
        size, _ = node
        print(human_size(size))
        return
    for name in sorted(node.keys()):
        val = node[name]
        if isinstance(val, tuple):
            size, _ = val
            print('  ' * indent + f"{name} {human_size(size)}")
        else:
            print('  ' * indent + f"{name}")
            print_tree(val, indent + 1)


def main():
    arc = "C:/Users/gorde/Downloads/archive.zip"
    try:
        with zipfile.ZipFile(arc, 'r') as z:
            infos = z.infolist()
            if not infos:
                return
            tree = {}
            for info in infos:
                path = PurePosixPath(info.filename)
                parts = [p for p in path.parts if p]
                node = tree
                for i, part in enumerate(parts):
                    if i == len(parts) - 1 and not info.is_dir():
                        node[part] = (info.file_size, None)
                    else:
                        node = node.setdefault(part, {})
            print_tree(tree, 0)
    except Exception as e:
        print(e)


if __name__ == '__main__':
    main()
