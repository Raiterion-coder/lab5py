import shutil
from pathlib import Path
from datetime import datetime
import sys


def make_reserve_arc(source, dest):
    src = Path(source)
    dst = Path(dest)
    if not src.exists():
        raise FileNotFoundError(f"Source {source} not found")
    dst.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    base_name = dst / f"backup_{timestamp}"

    archive_name = shutil.make_archive(str(base_name), 'zip', root_dir=str(src))
    return archive_name


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print('Usage: python3 task4.py source_dir dest_dir')
    else:
        print(make_reserve_arc(sys.argv[1], sys.argv[2]))
