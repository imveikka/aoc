from sys import argv
import heapq
from functools import partial, reduce
from multiprocessing import Pool


INSTRUCTIONS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}


def find_routes(path, robots, shelters):

    path = set(path)
    shelters = set(shelters)
    routes = {}

    for robot in robots:
        distances = {robot: 0}
        heap = [(distances[robot], "", robot)]
        visited = set()
        best = None
        while True:
            dist, route, root = heapq.heappop(heap)
            if root in visited or dist > distances[root]: # stale entry
                continue
            if root in shelters:
                break
            i, j = root
            for instruction, (di, dj) in INSTRUCTIONS.items():
                neighbor = i + di, j + dj 
                new_dist = distances[root] + 1
                if (neighbor in path and
                    new_dist < distances.get(neighbor, float("inf"))):
                    distances[neighbor] = new_dist
                    heapq.heappush(heap, (new_dist, route + instruction, neighbor))
            visited.add(best)
        routes[robot] = route

    return routes


def find_parallel(path, robots, shelters):

    all_routes = find_routes(path, path, shelters)
    bounds = {key: len(val) for key, val in all_routes.items()}

    path = set(path)
    shelters = set(shelters)
    visited = set()

    heuristic = lambda x: max(bounds[p] for p in x)
    distances = {robots: heuristic(robots)}
    heap = [(distances[robots], robots, "")]

    while True:
        dist, state, route = heapq.heappop(heap)
        if dist > distances[state]: # stale entry
            continue
        visited.add(state)
        if all(p in shelters for p in state):
            break
        for instruction, (di, dj) in INSTRUCTIONS.items():
            neighbors = tuple((i+di, j+dj) for i, j in state)
            fixed = tuple(n if n in path else r 
                          for n, r in zip(neighbors, state))
            if fixed in visited:
                continue
            new_dist = dist + 1 + heuristic(fixed)
            if new_dist < distances.get(fixed, float("inf")):
                distances[fixed] = new_dist
                heapq.heappush(heap, (new_dist, fixed, route + instruction))
    return route


def solve(region, fun):
    rows = region.splitlines()
    path = tuple((i, j) for i, row in enumerate(rows)
                 for j in range(len(row)) if row[j] in ".@S")
    robots = tuple((i, j) for i, j in path if rows[i][j] == "@")
    shelters = tuple((i, j) for i, j in path if rows[i][j] == "S")
    return fun(path, robots, shelters)


def silver(puzzle):
    lengths = []
    fun = partial(solve, fun=find_routes)
    with Pool() as pool:
        routes = pool.map(fun, puzzle.split("\n\n"))
    lengths = (sum(map(len, r.values())) for r in routes)
    result = reduce(lambda x, y: x * y, lengths, 1)
    print(result)
        

def gold(puzzle):
    lengths = []
    fun = partial(solve, fun=find_parallel)
    with Pool() as pool:
        routes = pool.map(fun, puzzle.split("\n\n"))
    lengths = map(len, routes)
    result = reduce(lambda x, y: x * y, lengths, 1)
    print(result)


if __name__ == "__main__":

    with open(argv[1]) as f:
        puzzle = f.read()
    
    silver(puzzle)
    gold(puzzle)
