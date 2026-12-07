from sys import argv
from z3 import Real, Solver, sat


def deduce(instructions):

    locations = {}
    ids = set()
    splitted = [inst.split() for inst in instructions]

    # Add known ones
    for id, _, _, coords in filter(lambda x: x[2] == "at", splitted):
        locations[id] = tuple(map(float, coords.split(",")))

    def update_between(id1, id2, id3):
        k1 = id1 in locations  
        k2 = id2 in locations  
        k3 = id3 in locations  
        match (k1, k2, k3):
            case (True, True, True):
                return True
            case (False, True, True):
                p2, p3 = locations[id2], locations[id3]
                p1 = ((p2[0] + p3[0]) / 2, (p2[1] + p3[1]) / 2)
                locations[id1] = p1
                return True
            case (True, False, True):
                p1, p3 = locations[id1], locations[id3]
                p2 = ((2 * p1[0] - p3[0]), (2 * p1[1] + p3[1]))
                locations[id2] = p2
                return True
            case (True, True, False):
                p1, p2 = locations[id1], locations[id2]
                p3 = ((2 * p1[0] - p2[0]), (2 * p1[1] + p2[1]))
                locations[id3] = p3
                return True
        return False

    def update_shift(id1, id2, shift):
        k1 = id1 in locations
        k2 = id2 in locations
        dx, dy = shift
        match (k1, k2):
            case (False, True):
                p2 = locations[id2]
                p1 = (p2[0] + dx, p2[1] + dy)
                locations[id1] = p1
                return True
            case (True, False):
                p1 = locations[id1]
                p2 = (p1[0] - dx, p1[1] - dy)
                locations[id2] = p2
                return True
        return False

    # Deduce rest in cycle as more information is gained
    rest = list(filter(lambda x: x[2] != "at", splitted))
    fails = 0
    while rest:
        inst = rest.pop(0)
        if inst[2] == "between":
            id1, id2, id3 = inst[0], inst[3], inst[5]
            ids |= {id1, id2, id3}
            if update_between(id1, id2, id3):
                fails = 0
                continue
        else: # from
            id1, id2 = inst[0], inst[4]
            ids |= {id1, id2}
            if update_shift(id1, id2, map(float, inst[2].split(","))):
                fails = 0
                continue
        rest.append(inst)
        fails += 1
        if fails == len(rest):
            # Some coordinates cannot be determined using naive deduction
            break
    rest_dict = {id: " ".join(info) for id, _, *info in rest}

    return locations, rest_dict, ids


def silver(puzzle):
    locations, _, _ = deduce(puzzle.splitlines())
    print(",".join(map(lambda x: f"{x:.0f}", locations["SHOVEL"])))


def gold(puzzle):
    instructions = puzzle.splitlines()
    _, _, ids = deduce(instructions)

    points = {key: (Real(f"{key}_x"), Real(f"{key}_y")) for key in ids}

    equations = []
    for instruction in instructions:
        splitted = instruction.split()
        match splitted[2]:
            case "at":
                px, py = points[splitted[0]]
                x, y = map(float, splitted[3].split(","))
                equations.extend([px == x, py == y])
            case "between":
                id1, id2, id3 = splitted[0], splitted[3], splitted[5]
                (x1, x2, x3), (y1, y2, y3) = zip(points[id1], points[id2], points[id3])
                equations.extend([2*x1 == x2 + x3, 2*y1 == y2 + y3])
            case _: # from
                id1, id2 = splitted[0], splitted[4]
                (x1, x2), (y1, y2) = zip(points[id1], points[id2])
                dx, dy = map(float, splitted[2].split(","))
                equations.extend([x1 == x2 + dx, y1 == y2 + dy])

    s = Solver()
    s.add(*equations)

    if s.check() == sat:
        model = s.model()
        x, y = points["X"]
        print(f"{model[x]},{model[y]}")


with open(argv[1]) as f:
    puzzle = f.read()


silver(puzzle)
gold(puzzle)
