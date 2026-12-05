from itertools import combinations, pairwise
from tqdm import tqdm

def read_input(path):
    with open(path, "r") as f:
        lines = f.read().splitlines()
    manuals = []
    for line in lines:
        columns = line.split()
        diagram, wirings, joltage = columns[0], columns[1:-1], columns[-1]
        row = [tuple(state == "#" for state in diagram.strip("[]"))]
        row.extend([eval(wiring.replace(")", ",)")) for wiring in wirings])
        row.append(eval(joltage.replace("{", "(").replace("}", ")")))
        manuals.append(row)
    return manuals

def press_light(diagram, wiring):
    return tuple(state ^ True if i in wiring else state
        for i, state in enumerate(diagram))

def press_joltage(joltage, wiring):
    return tuple(level + 1 if i in wiring else level
        for i, level in enumerate(joltage))

def min_presses(diagram, wirings): 
    table = {}
    # a wild quess: a button needs to be presses twise at most
    available = {wiring: 2 for wiring in wirings}
    def search(curr, presses):
        if curr not in table:
            table[curr] = presses
        elif presses >= table[curr]:
            return
        else:
            table[curr] = min(table[curr], presses)
        for wiring in wirings:
            if available[wiring] == 0:
                continue
            available[wiring] -= 1
            search(press_light(curr, wiring), presses+1)
            available[wiring] += 1
    search((False,) * len(diagram), 0)
    return table[diagram]

def max_repeats(joltage, wiring):
    return min(joltage[i] for i in wiring)

def min_presses_joltage(joltage, wirings):
    table = {}
    def search(curr, presses, wirings):
        if not wirings:
            return
        elif curr not in table:
            table[curr] = presses
        elif presses > table[curr]:
            return
        else:
            table[curr] = min(table[curr], presses)
        search(curr, presses, wirings[1:])
        for i in range(1, max_repeats(joltage, wirings[0]) + 1):
            curr = press_joltage(curr, wirings[0])
            search(curr, presses+i, wirings[1:])
    search((0,) * len(joltage), 0, wirings)
    return table[joltage]

def silver(path):
    out = 0
    manuals = read_input(path)
    for manual in tqdm(manuals):
        out += min_presses(manual[0], manual[1:-1])
    return out

def gold(path):
    out = 0
    manuals = read_input(path)
    manuals = read_input(path)
    for manual in tqdm(manuals):
        out += min_presses_joltage(manual[-1], manual[1:-1])
    return out

if __name__ == "__main__":
    print(silver("./input.txt"))
    print(gold("./test.txt"))
