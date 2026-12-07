from sys import argv
from itertools import product
from functools import reduce, cache
import re

# lol
import sys
sys.setrecursionlimit(10000)


@cache
def apply(num, oper):
    old = new = num
    if m := re.match(r"\[(\d+)\]", oper):   # append
        new = int(f"{num}{m.group(1)}")
    elif m := re.match(r"\[\*(\d+)\]", oper):   # multiplication
        new = num * int(m.group(1))
    elif m := re.match(r"\[/(\d+)\]", oper):    # division
        new = num // int(m.group(1))
    elif m := re.match(r"\[(\d)->(\d+)\]", oper):   # replace
        a, b = m.groups()
        new = int(str(num).replace(a, b))
    elif m := re.match(r"\[oct\]", oper):   # octal representation
        new = octal(num)
    elif m := re.match(r"\[bksp\]", oper):  # right shift
        new = num // 10
    return new if len(str(new)) < 5 else old


def octal(num):
    remainders = []
    while True:
        num, rem = num // 8, num % 8
        remainders.append(str(rem))
        if num == 0: break
    if remainders:
        return int("".join(remainders[::-1]))
    return 0


def silver(puzzle):
    buttons = puzzle[:-1].split()
    combos = product(buttons, repeat=3)
    numbers = {reduce(apply, combo, 0) for combo in combos}
    print(sum(numbers))


def gold(puzzle):
    buttons = puzzle[:-1].split()
    numbers = set()
    def search(num):
        if num in numbers:
            return
        numbers.add(num)
        for button in buttons:
            search(apply(num, button))
    search(0)
    print(sum(numbers))


with open(argv[1]) as f:
    puzzle = f.read()

silver(puzzle)
gold(puzzle)
