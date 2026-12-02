# The code assumes that the both waypoints and the program is
# found from the input file, separated by new line.

from os import read
from sys import argv
from itertools import cycle
from collections import Counter


def silver(puzzle_input):
    waypoints = "roygbv"
    program = puzzle_input[:-1]
    repeating = cycle(waypoints)
    distance = 0
    next(repeating)
    for next_point in program:
        while True:
            distance += 1
            if next(repeating) == next_point:
                break
    print(distance)


def gold(puzzle_input):
    waypoints = "roygbv"
    program = puzzle_input[:-1]
    remainding_points = Counter(program)
    n_waypoints = len(waypoints)

    def get_distance(location, waypoint):
        distance = 0
        for _ in range(n_waypoints):
            distance += 1
            if waypoints[(location + distance) % n_waypoints] == waypoint:
                break
        return distance

    distance = 0
    for _ in range(len(remainding_points)):
        dists = {wp: get_distance(distance, wp) for wp in remainding_points}        
        selected = max(dists, key=lambda wp: dists[wp])
        distance += dists[selected]
        # Remainding of selected type of waypoints will be
        # at longest distance of 6 until they run out
        distance += 6 * (remainding_points[selected] - 1)
        del remainding_points[selected]

    print(distance)


with open(argv[1]) as f:
    puzzle_input = f.read()

silver(puzzle_input)
gold(puzzle_input)
