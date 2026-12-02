"""Day 1: https://adventofcode.com/2026/day/1"""

from collections import defaultdict

EXPECTED = {1: 186276, 2: 193050}


def parse(data: str):
    return [int(x) for x in data.splitlines()]


def part1(data: str):
    histogram: defaultdict[int, int] = defaultdict(int)
    for x in parse(data):
        histogram[x] += 1
    pairs = sorted(histogram.items(), key=lambda x: -x[1])
    result = 1
    for i in range(3):
        result *= pairs[i][0]

    return result


def part2(data: str):
    histogram: defaultdict[int, int] = defaultdict(int)
    for x in parse(data):
        histogram[x] += 1
    pairs = sorted(histogram.items(), key=lambda x: x[1])
    result = 1
    for i in range(3):
        result *= pairs[i][0]

    return result
