import sys


def main():
    args = sys.argv[1:]
    sort_flag = False
    if '--sort' in args:
        sort_flag = True
        args = [a for a in args if a != '--sort']
    pairs = []
    for a in args:
        if '=' in a:
            k, v = a.split('=', 1)
            pairs.append((k, v))
    if sort_flag:
        pairs.sort(key=lambda x: x[0])
    for k, v in pairs:
        print(f"Key: {k} Value: {v}")


if __name__ == '__main__':
    main()
