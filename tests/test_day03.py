import pytest

from aoc.days.day03 import part1, part2

MAPS_BY_SQUARE_COUNT = {
    1: [
        """
#...#
.....
.....
.....
#...#
""",
        """
.#..#
.....
.....
.#..#
.....
""",
        """
.....
.....
.##..
.##..
.....
""",
        """
#.###
.##.#
##.##
.#.#.
.##.#
""",
    ],
    2: [
        """
#..#
.##.
.##.
#..#
""",
        """
#...#
.....
..#.#
.....
#.#.#
""",
        """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""",
        """
.##..
.##.#
.....
#.##.
..##.
""",
    ],
    5: [
        """
#.#.#
.....
#.#.#
.....
#.#.#
""",
    ],
    30: [
        """
#####
#####
#####
#####
#####
""",
    ],
}

PART1 = [
    pytest.param(grid, count, id=f"{count}-squares-{i}")
    for count, grids in MAPS_BY_SQUARE_COUNT.items()
    for i, grid in enumerate(grids, start=1)
]
PART2: list = []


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
