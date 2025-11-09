import argparse

parser = argparse.ArgumentParser(add_help=True)
parser.add_argument('params', nargs='*')

if __name__ == '__main__':
    args = parser.parse_args()
    if not args.params:
        print('no args')
    else:
        for p in args.params:
            print(p)
