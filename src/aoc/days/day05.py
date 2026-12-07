"""Day 5: https://adventofcode.com/2026/day/5"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class Opcode(ABC):
    """A button on the device; pressing it transforms the displayed value."""

    def apply(self, value: int) -> int:
        """Return the displayed value after pressing this button."""
        new_value = self._apply(value)
        if new_value > 9999:
            return value
        return new_value

    @abstractmethod
    def _apply(self, value: int) -> int:
        """This button's own transformation of the displayed value."""

    @classmethod
    def parse(cls, text: str) -> "Opcode":
        """Returns an instance of a subclass according to which kind
        of opcode it is."""
        if "->" in text:
            return Replace.parse(text)
        if text == "[oct]":
            return Octal()
        if text == "[bksp]":
            return Backspace()
        if "*" in text:
            return Multiply(int(text[2:-1]))
        if "/" in text:
            return Divide(int(text[2:-1]))
        return Append(int(text[1:-1]))


@dataclass(frozen=True)
class Append(Opcode):
    """[A]: append the digits A to the value (0 is replaced by A)."""

    digits: int

    def _apply(self, value: int) -> int:
        return value * 10 + self.digits


@dataclass(frozen=True)
class Multiply(Opcode):
    """[*A]: multiply the value by A."""

    factor: int

    def _apply(self, value: int) -> int:
        return value * self.factor


@dataclass(frozen=True)
class Divide(Opcode):
    """[/A]: divide the value by A, rounded down."""

    divisor: int

    def _apply(self, value: int) -> int:
        return value // self.divisor


@dataclass(frozen=True)
class Replace(Opcode):
    """[A->B]: replace every instance of A in the value with B."""

    old: str
    new: str

    @classmethod
    def parse(cls, text: str) -> "Replace":
        parts = [t.replace("[", "").replace("]", "") for t in text.split("->")]
        return cls((parts[0]), (parts[1]))

    def _apply(self, value: int) -> int:
        value_s = str(value)
        chars = [self.new if c == self.old else c for c in value_s]
        return int("".join(chars))


@dataclass(frozen=True)
class Octal(Opcode):
    """[oct]: replace the value with the digits of its octal representation."""

    def _apply(self, value: int) -> int:
        return int(oct(value)[2:])


@dataclass(frozen=True)
class Backspace(Opcode):
    """[bksp]: remove the rightmost digit (a one-digit value becomes 0)."""

    def _apply(self, value: int) -> int:
        return value // 10


def parse(data: str):
    return [Opcode.parse(op) for op in data.split(" ")]


def part1(data: str):
    buttons = parse(data)

    # just do repeat=3.  the problem calls for 3 or fewer button
    # presses, but a sequence of less than 3 is equivalent to
    # inserting [bksp] at the front.
    button_combinations = product(buttons, repeat=3)
    values = set()
    for order in button_combinations:
        result = 0
        for op in order:
            result = op.apply(result)
        values.add(result)
    return sum(values)


def part2(data: str):
    buttons = parse(data)

    # this time, rather than generating all combinations, we'll do a
    # breadth-first search.
    queue = [0]
    visited = {0}
    while len(queue) > 0:
        value = queue.pop(0)
        for button in buttons:
            new_value = button.apply(value)
            if new_value in visited:
                continue
            visited.add(new_value)
            queue.append(new_value)
    return sum(visited)
