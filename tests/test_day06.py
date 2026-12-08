import pytest

from aoc.days.day06 import part1, part2

EXAMPLE = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

PART1 = [(EXAMPLE, 6)]
PART2 = [(EXAMPLE, None)]


@pytest.mark.parametrize("data, expected", PART1)
def test_part1(data, expected):
    if expected is None:
        pytest.skip("no expected answer yet")
    assert part1(data.strip("\n")) == expected


@pytest.mark.parametrize("data, expected", PART2)
def test_part2(data, expected):
    if expected is None:
        pytest.skip("no expected answer yet")
    assert part2(data.strip("\n")) == expected
