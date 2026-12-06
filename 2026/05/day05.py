import re
from collections import deque
from collections.abc import Callable
from pathlib import Path

import pytest


def parse_button(label: str) -> Callable[[int], int]:
    match label:
        case s if m := re.fullmatch(r"(\d)", s):
            op = int(m.group(1))
            return lambda v: (v * 10) + op
        case s if m := re.fullmatch(r"\*(\d)", s):
            op = int(m.group(1))
            return lambda v: v * op
        case s if m := re.fullmatch(r"\/(\d)", s):
            op = int(m.group(1))
            return lambda v: v // op
        case s if m := re.fullmatch(r"(\d)->(\d)", s):
            lhs, rhs = m.groups()
            return lambda v: int(str(v).replace(lhs, rhs))
        case s if m := re.fullmatch(r"oct", s):
            return lambda v: int(oct(v)[2:])
        case s if m := re.fullmatch(r"bksp", s):
            return lambda v: v // 10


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
            if next <= 9999 and next not in visited:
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
        ("[9]", sum([0, 9, 99, 999, 9999])),
        ("[9] [*9] [/2] [1->9] [oct] [bksp]", 35332647),
    ],
)
def test_part2(text, expected):
    assert part2(text) == expected


if __name__ == "__main__":
    puzzle = (Path(__file__).parent / "puzzle.txt").read_text()
    print("Part 1:", part1(puzzle))
    print("Part 2:", part2(puzzle))
