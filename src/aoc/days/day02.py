"""Day 2: https://adventofcode.com/2026/day/2"""

from enum import Enum
from typing import Sequence, List


class Waypoint(Enum):
    R = 0
    O = 1
    Y = 2
    G = 3
    B = 4
    V = 5


def parse(data: str):
    return [Waypoint[s.upper()] for s in data]


def _distance(waypoints: Sequence[Waypoint]) -> int:
    distance = 0
    current_spot = Waypoint.R
    for point in waypoints:
        hop = point.value - current_spot.value
        if current_spot.value >= point.value:
            hop += len(Waypoint)
        distance += hop
        current_spot = point
    return distance


def part1(data: str):
    waypoints = parse(data)
    return _distance(waypoints)


def part2(data: str):
    # key insight is that once the robot is on a color, it should continually re-travel to that same color to rack up distance.
    # the robot starts on red so we should always try that one first.
    original_waypoints = parse(data)
    new_waypoints: List[Waypoint] = []
    rearrange_order = [
        Waypoint.R,
        Waypoint.V,
        Waypoint.B,
        Waypoint.G,
        Waypoint.Y,
        Waypoint.O,
    ]
    assert len(rearrange_order) == len(Waypoint)
    for point in rearrange_order:
        count = sum(1 for x in original_waypoints if x == point)
        for i in range(count):
            new_waypoints.append(point)
    return _distance(new_waypoints)
