from sys import argv
from itertools import batched, combinations


def equals(str_a, str_b):
    # Custom str(a) == str(b) handling "?" as wildgards.
    # Shorter string is kind off right-padded with "?"
    for a, b in zip(str_a, str_b):
        if a != "?" and b != "?" and a != b:
            return False
    return True


def silver(puzzle):
    codes = puzzle.splitlines()
    total = 0
    for code in codes:
        for n in range(1, len(code) + 1):
            # Check if all pairs of substrings are "equivalent"
            if all(map(lambda x: equals(*x),
                       combinations(batched(code, n), 2))):
                total += n
                break
    print(total)


def gold(puzzle):
    # I was so scared that this will never complete.
    # However, just cutting the split from previous solution 
    # and using plain `combinations` seems to be perfectly fine.
    code = "".join(puzzle.splitlines())
    for n in range(1, len(code) + 1):
        # Check if all pairs of substrings are "equivalent"
        if all(map(lambda x: equals(*x),
                   combinations(batched(code, n), 2))):
            print(n)
            break


with open(argv[1], "r") as f:
    puzzle = f.read()


silver(puzzle)
gold(puzzle)
