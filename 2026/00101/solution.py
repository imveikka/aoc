from os import get_terminal_size
from sys import argv
from itertools import product, combinations


def collect(connections):
    glist = {}
    for connection in connections:
        src, dsts = connection.split("-")
        src = int(src)
        dsts = list(map(int, dsts.split(",")))
        glist.setdefault(src, set()).update(dsts)
        for dst in dsts:
            glist.setdefault(dst, set()).add(src)
    return glist


def move_diagonally(glist, root, neighbors):
    while len(neighbors) == 2:
        u, v = neighbors
        root = (glist[u] & glist[v] - {root}).pop()
        neighbors = glist[root] - neighbors
        yield root


def get_diags(glist, root):
    ids = set()
    for u, v in combinations(glist[root], r=2):
        ids |= (glist[u] & glist[v])
    return ids - {root}


def get_distance(glist, id, start):
    # Good ol' Dijkstra
    visited = set()
    distance = {start: 0}
    closest = id
    for _ in range(len(glist)):
        not_visited = list(filter(lambda x: x not in visited, distance))
        closest = min(not_visited, key=lambda x: distance[x])
        if closest == id:
            break
        visited.add(closest)
        for neighbor in glist[closest]:
            alt = distance[closest] + 1
            if alt < distance.get(neighbor, 1_000_000):
                distance[neighbor] = alt
    return distance[closest]


def range_intersect(r1, r2):
    return range(max(r1.start, r2.start), min(r1.stop, r2.stop))


def manhattan(p1, p2):
    return sum(abs(a - b) for a, b in zip(p1, p2))


def sign(x):
    return 1 if x >= 0 else -1


def silver(puzzle):
    connections = puzzle.splitlines()
    glist = collect(connections)

    # Assumes square grid
    side_length = int(len(glist) ** 0.5)

    # Travel "diagonally" from any corner towards center
    root = min(glist, key=lambda x: len(glist[x]))
    neighbors = glist[root]
    traveller = move_diagonally(glist, root, neighbors)
    for _ in range(side_length // 2):
        root = next(traveller)
    print(root)


def gold(puzzle):
    
    connections = puzzle.splitlines()
    glist = collect(connections)

    # Assumes square grid
    side_length = int(len(glist) ** 0.5)

    references = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    # Find more references
    for u, v in combinations(references, r=2):
        # from u to v
        (x1, y1), (x2, y2) = references[u], references[v]
        dists = {n: get_distance(glist, v, n) for n in get_diags(glist, u)}
        n_min = min(dists, key=lambda k: dists[k])
        sx = sign(x2 - x1)
        sy = sign(y2 - y1)
        neighbors = (glist[u] & glist[n_min])
        # There is likely more intelligent approach to
        # adding these reference points, and by more intelligent
        # I mean faster way with lesser significant points
        for i, new in enumerate(move_diagonally(glist, u, neighbors), 1):
            references[new] = (x1 + i * sx, y1 + i * sy)

    # Shrink the possible point location based on the distance
    # from the known point
    range_x = range(29 - side_length, 56 + side_length + 1)
    range_y = range(30 - side_length, 59 + side_length + 1)
    distances = {}
    for id, (x, y) in references.items():
        d = get_distance(glist, 2026, id)
        range_x = range_intersect(range_x, range(x - d, x + d + 1))
        range_y = range_intersect(range_y, range(y - d, y + d + 1))
        distances[id] = d

    # Find all "eligible" points, with old and new reference points
    eligible = []
    for point in product(range_x, range_y):
        if all(manhattan(point, references[id]) == distances[id]
               for id in distances):
            eligible.append(point)
    print(" ".join(map(lambda x: ",".join(map(str, x)), eligible)))


with open(argv[1]) as f:
    puzzle = f.read()

silver(puzzle)
gold(puzzle)
