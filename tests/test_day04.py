import pytest

from aoc.days.day04 import ops_for_barcode, part1, part2

# barcode -> expected integer.  Add a line here to test a new barcode.
BARCODES: dict[str, int] = {
    "rgbrgbrgbr": 3,
    "?rv": 2,
    "o??v???y": 5,
    "??bg?v??": 4,
    "??b?????": 1,
    "???": 1,
}

EXAMPLE = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

PART1 = [(EXAMPLE, 16)]
PART2 = [
    (
        """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
""",
        16,
    )
]


@pytest.mark.parametrize(
    "barcode, expected",
    [pytest.param(b, n, id=b) for b, n in BARCODES.items()],
)
def test_ops_for_barcode(barcode, expected):
    assert ops_for_barcode(barcode) == expected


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
