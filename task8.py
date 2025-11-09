import argparse

parser = argparse.ArgumentParser(add_help=True)
parser.add_argument('params', nargs='*')

if __name__ == '__main__':
    args = parser.parse_args()
    if not args.params:
        print('NO PARAMS')
    else:
        ints = []
        try:
            for p in args.params:
                try:
                    ints.append(int(p))
                except ValueError:
                    continue
            if len(ints) == 0:
                print('TOO FEW PARAMS')
            elif len(ints) == 1:
                print('TOO FEW PARAMS')
            elif len(ints) > 2:
                print('TOO MANY PARAMS')
            else:
                print(ints[0] + ints[1])
        except Exception as e:
            print(e.__class__.__name__)
