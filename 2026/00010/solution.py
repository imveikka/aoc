from sys import argv


def silver(puzzle):

    lines = puzzle[:-1].split("\n")
    height, width = len(lines), len(lines[0])
    
    # A very naive O(n^3) approach, logic being that taking two
    # tree at the same height should has two cornes at
    # same positions at equal distance below. We first collect
    # all such squares, regardless having trees or not.
    all_squares = []
    for y1, line in enumerate(lines[:-1]):
        locations = list(filter(lambda x: line[x] == "#", range(width)))
        for j, x1 in enumerate(locations):
            for _, x2 in enumerate(locations[j+1:]):
                diff = x2 - x1
                y2 = y1 + diff
                if y2 < height: all_squares.append((y1, x1, y2, x2))
    
    # Then it just a simple filtering procedure checking if each corner
    # has a tree. Number of filtered squares yields the solution.
    def check(square):
        y1, x1, y2, x2 = square
        # Assumes that at least one point has a tree
        return lines[y1][x1] == lines[y1][x2] == lines[y2][x1] == lines[y2][x2]

    squares = list(filter(check, all_squares))
    print(len(squares))


def gold(puzzle):

    lines = puzzle[:-1].split("\n")
    height, width = len(lines), len(lines[0])

    locations = [
            set(filter(lambda i: line[i] == "#", range(width)))
            for line in lines
            ]

    # Mega-epic O(n^4) search, will do as long as 
    # the forest if not too dense :-)
    squares = set()
    for y1, X1 in enumerate(locations[:]):
        for y2, X2 in enumerate(locations[y1+1:], y1+1):
            dy = y2 - y1
            for x1 in X1:
                for x2 in X2:
                    dx = x2 - x1
                    y3, x3 = y2 - dx, x2 + dy
                    y4, x4 = y3 - dy, x3 - dx
                    if (
                            -1 < y3 < height and
                            -1 < y4 < height and
                            x3 in locations[y3] and
                            x4 in locations[y4]
                            ):
                        # We may find the same square multiple times
                        squares.add(tuple(sorted((
                            (y1, x1),
                            (y2, x2),
                            (y3, x3),
                            (y4, x4)
                            ))))

    print(len(squares))
    

with open(argv[1]) as f:
    puzzle = f.read()

silver(puzzle)
gold(puzzle)
