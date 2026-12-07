"""Day 3: https://adventofcode.com/2026/day/3"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Grid:
    cells: list[list[bool]]

    @classmethod
    def from_string(cls, text: str) -> "Grid":
        rows = text.splitlines()
        return cls(cells=[[x == "#" for x in row] for row in rows])

    def __getitem__(self, pos: tuple[int, int]) -> bool:
        row, col = pos
        return self.cells[row][col]


def part1(data: str):
    grid = Grid.from_string(data)
    result = 0
    for i in range(len(grid.cells)):
        for j in range(len(grid.cells[0])):
            # now we just need to check each square size.
            max_square_size = min(len(grid.cells) - i, len(grid.cells[0]) - j)
            if max_square_size <= 1:
                continue

            # our "sizes" are actually one off.  instead of iterating
            # from 2 to 5 on the simple examples, we iterate 1 to 4.
            # this means we don't need to subtract one from each index
            # below.
            for size in range(1, max_square_size):
                if all(
                    [
                        grid.cells[i][j],
                        grid.cells[i + size][j],
                        grid.cells[i][j + size],
                        grid.cells[i + size][j + size],
                    ]
                ):
                    result += 1

    return result


def part2(data: str):

    grid = Grid.from_string(data)
    result = set()
    for i in range(len(grid.cells)):
        for j in range(len(grid.cells[0])):
            for x in range(0, len(grid.cells)):
                for y in range(0, len(grid.cells)):
                    if x == 0 and y == 0:
                        continue
                    try:
                        if i - y < 0 or i + x - y < 0:
                            continue
                        if all(
                            [
                                grid.cells[i][j],
                                grid.cells[i + x][j + y],
                                grid.cells[i - y][j + x],
                                grid.cells[i + x - y][j + y + x],
                            ]
                        ):
                            coordinates = frozenset(
                                [
                                    (i, j),
                                    (i + x, j + y),
                                    (i - y, j + x),
                                    (i + x - y, j + y + x),
                                ]
                            )
                            result.add(coordinates)
                    except IndexError:
                        continue
    return len(result)

    grid = Grid.from_string(data)
    count = 0
    cache = [[0 for _ in row] for row in grid.cells]
    # build the cache by starting at index 1.  by definition, a tree
    # on the edge cannot define a box because you need four trees!
    for i in range(1, len(grid.cells)):
        for j in range(1, len(grid.cells[0])):
            # skip empty cells
            if not grid.cells[i][j]:
                continue
            for x in range(i + 1, len(grid.cells)):
                for y in range(j + 1, len(grid.cells[0])):
                    pass
    return None
