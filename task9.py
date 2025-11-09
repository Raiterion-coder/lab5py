import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--sort', action='store_true')
parser.add_argument('pairs', nargs='*')

if __name__ == '__main__':
    args = parser.parse_args()
    pairs = []
    for p in args.pairs:
        if '=' in p:
            k, v = p.split('=', 1)
            pairs.append((k, v))
    if args.sort:
        pairs.sort(key=lambda x: x[0])
    for k, v in pairs:
        print(f"Key: {k} Value: {v}")
