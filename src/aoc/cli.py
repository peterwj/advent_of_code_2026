"""Advent of Code runner: `aoc new`, `aoc test`, `aoc run`."""

import datetime
import importlib
import os
import sys
import time
from pathlib import Path

import click

YEAR = 2026
PACKAGE_DIR = Path(__file__).resolve().parent
ROOT = PACKAGE_DIR.parents[1]
DAYS_DIR = PACKAGE_DIR / "days"
DATA_DIR = ROOT / "data"
TESTS_DIR = ROOT / "tests"
TEMPLATE = PACKAGE_DIR / "template.py.txt"
TEST_TEMPLATE = PACKAGE_DIR / "test_template.py.txt"

DAY = click.IntRange(1, 25)
day_argument = click.argument("day", type=DAY, required=False)
part_option = click.option(
    "-p",
    "--part",
    type=click.Choice(["1", "2"]),
    help="Only this part (default: both).",
)


def existing_days() -> list[int]:
    return sorted(int(p.stem[3:]) for p in DAYS_DIR.glob("day[0-9][0-9].py"))


def resolve_day(day: int | None) -> int:
    if day is not None:
        return day
    days = existing_days()
    if not days:
        raise click.ClickException("No days yet. Create one with `aoc new`.")
    return days[-1]


def load_day(day: int):
    name = f"aoc.days.day{day:02}"
    try:
        return importlib.import_module(name)
    except ModuleNotFoundError as e:
        if e.name != name:
            raise
        raise click.ClickException(
            f"Day {day} doesn't exist. Create it with `aoc new {day}`."
        )


def parts(part: str | None) -> list[int]:
    return [int(part)] if part else [1, 2]


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def read_input(day: int) -> str:
    path = DATA_DIR / f"day{day:02}" / "input.txt"
    if not path.exists() or not path.read_text().strip():
        raise click.ClickException(
            f"{rel(path)} is missing or empty. Paste your puzzle input into it."
        )
    return path.read_text().rstrip("\n")


def solve(module, part: int, data: str):
    start = time.perf_counter()
    answer = getattr(module, f"part{part}")(data)
    return answer, time.perf_counter() - start


def fmt_time(seconds: float) -> str:
    if seconds < 1:
        return f"{seconds * 1000:.1f} ms"
    return f"{seconds:.2f} s"


@click.group(context_settings={"help_option_names": ["-h", "--help"]})
def main():
    """Advent of Code solutions.

    DAY defaults to the most recent day wherever it is optional.
    """


@main.command()
@day_argument
def new(day: int | None):
    """Scaffold a new day (default: today in December, else the next day)."""
    days = existing_days()
    if day is None:
        today = datetime.date.today()
        if (
            (today.year, today.month) == (YEAR, 12)
            and today.day <= 25
            and today.day not in days
        ):
            day = today.day
        else:
            day = (days[-1] + 1) if days else 1
        if day > 25:
            raise click.ClickException("All 25 days already exist.")

    module_path = DAYS_DIR / f"day{day:02}.py"
    if module_path.exists():
        raise click.ClickException(f"{rel(module_path)} already exists.")

    test_path = TESTS_DIR / f"test_day{day:02}.py"
    input_path = DATA_DIR / f"day{day:02}" / "input.txt"
    module_path.write_text(TEMPLATE.read_text().format(day=day, year=YEAR))
    created = [module_path]
    for path, content in (
        (test_path, TEST_TEMPLATE.read_text().format(day=day)),
        (input_path, ""),
    ):
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
            created.append(path)

    click.secho(f"Day {day} ready:", bold=True)
    for path in created:
        click.echo(f"  {rel(path)}")
    click.echo(f"Puzzle: https://adventofcode.com/{YEAR}/day/{day}")


@main.command()
@day_argument
@part_option
def run(day: int | None, part: str | None):
    """Print the answers for DAY using your puzzle input."""
    day = resolve_day(day)
    module = load_day(day)
    data = read_input(day)
    for p in parts(part):
        answer, elapsed = solve(module, p, data)
        label = click.style(f"Day {day} part {p}", bold=True)
        if answer is None:
            click.echo(f"{label}: " + click.style("not implemented", dim=True))
        else:
            click.echo(
                f"{label}: {click.style(str(answer), fg='cyan')}  "
                + click.style(f"({fmt_time(elapsed)})", dim=True)
            )


@main.command()
@day_argument
@part_option
@click.option("-a", "--all", "all_days", is_flag=True, help="Test every day.")
@click.option("-w", "--watch", is_flag=True, help="Re-run whenever a file changes.")
def test(day: int | None, part: str | None, all_days: bool, watch: bool):
    """Run DAY's unit tests (tests/test_dayNN.py) with pytest."""
    if all_days:
        target = TESTS_DIR
    else:
        target = TESTS_DIR / f"test_day{resolve_day(day):02}.py"
        if not target.exists():
            raise click.ClickException(f"{rel(target)} doesn't exist.")
    pytest_args = [str(target)]
    if part:
        pytest_args += ["-k", f"part{part}"]
    if watch:
        command = ["-m", "pytest_watcher", str(ROOT), "--now", "--clear", *pytest_args]
    else:
        command = ["-m", "pytest", *pytest_args]
    os.chdir(ROOT)
    os.execv(sys.executable, [sys.executable, *command])
