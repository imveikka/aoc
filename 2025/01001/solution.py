from itertools import combinations, pairwise
from tqdm import tqdm

def read_input(path):
    with open(path, "r") as f:
        lines = f.read().splitlines()
    return [list(map(int, line.split(","))) for line in lines]

def abs_diff(v1, v2):
    return [abs(e1 - e2) + 1 for e1, e2 in zip(v1, v2)]

def area(sides):
    return sides[0] * sides[1]

def build_hull(points):
    points = sorted(points, key=lambda x: tuple(x))
    hull = [range(points[-1][1], 0) for _ in range(points[-1][0] + 1)]
    horizontal = filter(lambda x: x[0][1] == x[1][1], combinations(points, 2))
    for p1, p2 in horizontal:
        for x in range(p1[0], p2[0]+1):
            hull[x] = range(
                min(hull[x].start, p1[1]),
                max(hull[x].stop, p1[1])
            )
    return hull

def in_hull(corners, hull, points):
    (x1, y1), (x2, y2) = corners
    x1, x2 = sorted((x1, x2))
    y1, y2 = sorted((y1, y2))
    if any(x1 < x < x2 and y1 < y < y2 for x, y in points): return False
    for x in range(x1, x2+1):
        if y1 < hull[x].start or y2 > hull[x].stop:
            return False
    return True

def silver(path):
    points = read_input(path)
    all_sides = map(lambda x: abs_diff(x[0], x[1]), combinations(points, 2))
    all_areas = map(area, all_sides)
    out = max(all_areas)
    return out

def gold(path):
    out = 0
    points = read_input(path)
    points = sorted(points, key=lambda x: tuple(x))
    hull = build_hull(points)
    pairs = combinations(points, 2)
    pairs = filter(lambda x: in_hull(x, hull, points), tqdm(list(pairs)))
    all_sides = map(lambda x: abs_diff(x[0], x[1]), pairs)
    all_areas = map(area, all_sides)
    out = max(all_areas)
    return out

if __name__ == "__main__":
    print(silver("./input.txt"))
    print(gold("./input.txt"))
