# Advent of Code 2026

Python solutions, managed with [uv](https://docs.astral.sh/uv/).

## Daily workflow

```sh
uv run aoc new          # scaffold today's day (or `aoc new 7`)
```

This creates:

- `src/aoc/days/dayNN.py` — `part1(data)` and `part2(data)`, plus `EXPECTED`
- `data/dayNN/example1.txt` — paste the example from the puzzle text
- `data/dayNN/input.txt` — paste your puzzle input (gitignored)

Set the example's answer in `EXPECTED = {1: ..., 2: ...}`, then:

```sh
uv run aoc test         # run the example(s), compare against EXPECTED
uv run aoc run          # run on your real input
```

If part 2 uses a different example, put it in `data/dayNN/example2.txt`;
otherwise part 2 reuses `example1.txt`.

## Options

- The day defaults to the most recent one: `aoc run 3`, `aoc test 3` to pick another.
- `-p 1` / `-p 2` runs a single part.
- `aoc run -e` runs on the example input and just prints the answer.
- `aoc test --all` checks every day.

## Pre-commit hook

`.githooks/pre-commit` runs black on staged Python files and then
`aoc test --all`. Enable it once per clone:

```sh
git config core.hooksPath .githooks
```
