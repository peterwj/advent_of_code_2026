import pytest

from aoc.days.day03 import part1, part2

PART1_MAPS = {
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

PART2_MAPS = {
    1: [
        """
#...#
.....
.....
.....
#...#
""",
        """
.#...
....#
.....
#....
...#.
""",
        """
..#..
.....
#...#
.....
..#..
""",
        """
....#..
.......
#......
.......
......#
.......
..#....
""",
    ],
    6: [
        """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""",
        """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""",
    ],
    5: [
        """
#.###
.##.#
##.##
.#.#.
.##.#
""",
    ],
    196: [
        """
#######
#######
#######
#######
#######
#######
#######
""",
    ],
}


def cases(maps_by_square_count):
    return [
        pytest.param(grid, count, id=f"{count}-squares-{i}")
        for count, grids in maps_by_square_count.items()
        for i, grid in enumerate(grids, start=1)
    ]


PART1 = cases(PART1_MAPS)
PART2 = cases(PART2_MAPS)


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
