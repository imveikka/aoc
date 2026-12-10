from os import terminal_size
from sys import argv
from itertools import product, combinations


#                0       1        2       3
#                <       v        ^       >
DIRECTIONS = ((0, -1), (1, 0), (-1, 0), (0, 1))
EXPECTED = {
        '|' : (set(), {'L', 'J', '|'}, {'7', 'F', '|'}, set()),
        '-' : ({'F', 'L', '-'}, set(), set(), {'J', '7', '-'}),
        'J' : ({'F', 'L', '-'}, set(), {'7', 'F', '|'}, set()),
        'L' : (set(), set(), {'7', 'F', '|'}, {'J', '7', '-'}),
        '7' : ({'F', 'L', '-'}, {'L', 'J', '|'}, set(), set()),
        'F' : (set(), {'L', 'J', '|'}, set(), {'J', '7', '-'}),
        '.' : [{'F', 'L', '-'}, {'L', 'J', '|'},
               {'7', 'F', '|'}, {'J', '7', '-'}]
        }
DURATIONS = {'|' : 2, '-' : 3, 'F' : 5, '7' : 7, 'L' : 11, 'J' : 13}


def print_grid(grid):
    for row in grid:
        print("".join(row))


def position_factor(i, j):
    return 1 + i + 1000 * j


def deduce(grid, i, j):
    neighbors = []
    for n, (dr, dc) in enumerate(DIRECTIONS):
        if c := checkout(grid, i+dr, j+dc):
            neighbors.append((n, c))

    strong = "" # strong candidates
    weak = ""   # weak candidates
    for (n1, c1), (n2, c2) in combinations(neighbors, 2):
        s = EXPECTED[c1][3-n1] & EXPECTED[c2][3-n2]
        if len(s) == 1:
            if c1 != "." and c2 != ".":
                strong += s.pop()
            else:
                weak += s.pop()

    if len(strong) == 1: # unique solution
        return strong
    else: # weak solutions
        return weak


def checkout(grid, i, j):
    rows, cols = len(grid), len(grid[0])
    if 0 <= i < rows and 0 <= j < cols and grid[i][j] != "#":
        return grid[i][j]
    return None


def silver(puzzle):
    grid = [list(line) for line in puzzle.splitlines()]
    rows, cols = len(grid), len(grid[0])
    damages = [(i, j) for i, j in product(range(rows), range(cols))
               if grid[i][j] == "."]

    trials = len(damages) - 1
    while trials < len(damages):
        i, j = damages.pop(0)
        solutions = deduce(grid, i, j)
        if len(solutions) == 1:
            grid[i][j] = solutions
            trials = 0
            continue
        trials += 1
        damages.append((i, j))

    cost = 0
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            cost += position_factor(i, j) * DURATIONS.get(c, 0)
    print(cost)


def gold(puzzle):
    grid = [list(line) for line in puzzle.splitlines()]
    rows, cols = len(grid), len(grid[0])
    damages = [(i, j) for i, j in product(range(rows), range(cols))
               if grid[i][j] == "."]

    trials = len(damages) - 1
    weak = {}
    while trials < len(damages):
        i, j = damages.pop(0)
        solutions = deduce(grid, i, j)
        if len(solutions) == 1:
            grid[i][j] = solutions
            if (i, j) in weak: del weak[i, j]
            trials = 0
            continue
        else:
            weak[i, j] = solutions
        trials += 1
        damages.append((i, j))

    print_grid(grid)
    print(weak)

    cost = 0
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            cost += position_factor(i, j) * DURATIONS.get(c, 0)



    
    


with open(argv[1]) as f:
    puzzle = f.read()


silver(puzzle)
gold(puzzle)
