from sys import argv


def silver(file):

    with open(file) as f:
        ids = map(int, f.readlines())

    # A sane person would use Counter, but what the hell.
    counter = {}
    for id in ids:
        counter[id] = counter.setdefault(id, 0) + 1

    # Three first
    a, b, c = sorted(counter, key=lambda x: counter[x], reverse=True)[:3]
    print(a * b * c)


def gold(file):

    with open(file) as f:
        ids = map(int, f.readlines())

    counter = {}
    for id in ids:
        counter[id] = counter.setdefault(id, 0) + 1

    # Three last
    a, b, c = sorted(counter, key=lambda x: counter[x], reverse=False)[:3]
    print(a * b * c)


silver(argv[1])
gold(argv[1])
