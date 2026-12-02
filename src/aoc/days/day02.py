"""Day 2: https://adventofcode.com/2026/day/2"""

EXPECTED = {1: 16, 2: None}
from enum import Enum


class Waypoint(Enum):
    R = 0
    O = 1
    Y = 2
    G = 3
    B = 4
    V = 5


def parse(data: str):
    return [Waypoint[s.upper()] for s in data]


def part1(data: str):
    waypoints = parse(data)
    distance = 0
    current_spot = Waypoint.R
    for point in waypoints:
        hop = point.value - current_spot.value
        if current_spot.value >= point.value:
            hop += len(Waypoint)
        distance += hop
        current_spot = point
    return distance


def part2(data: str):
    lines = parse(data)
    return None
