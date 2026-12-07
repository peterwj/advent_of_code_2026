import pytest

from aoc.days.day05 import part1, part2

EXAMPLE = """[9] [*9] [/2] [1->9] [oct] [bksp]
"""

PART1 = [(EXAMPLE, 4268)]
PART2 = [(EXAMPLE, 35332647)]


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
