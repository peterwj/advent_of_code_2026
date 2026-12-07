"""Day 4: https://adventofcode.com/2026/day/4"""

from itertools import batched


def parse(data: str) -> list[str]:
    return data.splitlines()


def ops_for_barcode(barcode: str) -> int:
    """Map a single barcode to its integer value."""
    for proposed_ops_count in range(1, len(barcode) + 1):
        # break up the string into chunks, each of length proposed_ops_count.
        chunks = [
            "".join(batch) for batch in batched("".join(barcode), proposed_ops_count)
        ]
        proposed_ops = [c for c in chunks[0]]
        proposed_ops_compatible = True
        for chunk in chunks[1:]:
            for i in range(len(chunk)):
                if chunk[i] == proposed_ops[i]:
                    continue
                if chunk[i] == "?":
                    continue
                if proposed_ops[i] == "?":
                    proposed_ops[i] = chunk[i]
                else:
                    proposed_ops_compatible = False

        if proposed_ops_compatible:
            return len(proposed_ops)

    # shouldn't happen because there is always a valid instruction
    # sequence of the entire list.
    raise NotImplementedError


def part1(data: str) -> int:
    barcodes = parse(data)
    return sum([ops_for_barcode(b) for b in barcodes])


def part2(data: str) -> int:
    barcode = "".join([d.strip() for d in data.splitlines()])
    return ops_for_barcode(barcode)
