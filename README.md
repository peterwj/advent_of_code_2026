# Advent of Code 2026

Python solutions, managed with [uv](https://docs.astral.sh/uv/).

## Daily workflow

```sh
uv run aoc new          # scaffold today's day (or `aoc new 7`)
```

This creates:

- `src/aoc/days/dayNN.py` — `part1(data)` and `part2(data)`
- `tests/test_dayNN.py` — the day's sample inputs and expected answers
- `data/dayNN/input.txt` — paste your puzzle input (gitignored)

In the test file, paste the puzzle's example into `EXAMPLE` and replace the
`None` in `PART1` with the answer the puzzle gives:

```python
EXAMPLE = """
3   4
4   3
"""

PART1 = [(EXAMPLE, 11)]
PART2 = [(EXAMPLE, None)]
```

Each list holds `(input, expected)` pairs, so part 2 can use a different
string, and either part can have several examples. An expected answer of
`None` is skipped. Then:

```sh
uv run aoc test -w      # re-run the day's tests on every save
uv run aoc run          # run on your real input
```

## Options

- The day defaults to the most recent one: `aoc run 3`, `aoc test 3` to pick another.
- `-p 1` / `-p 2` runs a single part.
- `aoc test --all` runs every day's tests.
- `uv run pytest ...` works directly for other pytest flags.

## Pre-commit hook

`.githooks/pre-commit` runs `ruff format` on staged Python files and then
`aoc test --all`. Enable it once per clone:

```sh
git config core.hooksPath .githooks
```
