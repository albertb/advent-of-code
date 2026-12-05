import re
from collections import deque
from collections.abc import Callable
from pathlib import Path

import pytest


def parse_button(label: str) -> Callable[[int], int]:
    match label:
        case s if m := re.fullmatch(r"(\d)", s):
            op = int(m.group(1))

            def append(value: int) -> int:
                return (value * 10) + op

            return append
        case s if m := re.fullmatch(r"\*(\d)", s):
            op = int(m.group(1))

            def multiply(value: int) -> int:
                return value * op

            return multiply
        case s if m := re.fullmatch(r"\/(\d)", s):
            op = int(m.group(1))

            def divide(value: int) -> int:
                return value // op

            return divide
        case s if m := re.fullmatch(r"(\d)->(\d)", s):
            lhs, rhs = m.groups()

            def replace(value: int) -> int:
                return int(str(value).replace(lhs, rhs))

            return replace
        case s if m := re.fullmatch(r"oct", s):

            def to_oct(value: int) -> int:
                return int(oct(value)[2:])

            return to_oct
        case s if m := re.fullmatch(r"bksp", s):

            def bksp(value: int) -> int:
                return value // 10

            return bksp


def parse(text: str) -> list[Callable[[int], int]]:
    return [parse_button(b.strip("[]")) for b in text.split()]


def visit(buttons: list[Callable[[int], int]], display: int, level: int) -> set[int]:
    if level == 0:
        return {display}

    results = {display}
    for button in buttons:
        results.update(visit(buttons, button(display), level - 1))
    return results


def part1(text: str) -> int:
    return sum(visit(parse(text), 0, 3))


def visit2(buttons: list[Callable[[int], int]], display: int) -> set[int]:
    visited = {display}
    queue = deque([display])

    while queue:
        curr = queue.popleft()
        for button in buttons:
            next = button(curr)
            if next > 9999:
                # The screen can display at most four digits.
                continue
            if next not in visited:
                visited.add(next)
                queue.append(next)

    return visited


def part2(text: str) -> int:
    return sum(visit2(parse(text), 0))


@pytest.mark.parametrize(
    "text, expected",
    [("[1]", 123), ("[9] [*9] [/2] [1->9] [oct] [bksp]", 4268)],
)
def test_part1(text, expected):
    assert part1(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("[9]", 0 + 9 + 99 + 999 + 9999),
        ("[9] [*9] [/2] [1->9] [oct] [bksp]", 35332647),
    ],
)
def test_part2(text, expected):
    assert part2(text) == expected


if __name__ == "__main__":
    puzzle = (Path(__file__).parent / "puzzle.txt").read_text()
    print("Part 1:", part1(puzzle))
    print("Part 2:", part2(puzzle))
