import re
from pathlib import Path

import pytest
from z3 import Real, Solver, sat


def part1(text: str) -> tuple[int, int]:
    lines = [line for line in text.splitlines() if line]

    absolute: dict[str, tuple[int, int]] = {}
    relative: dict[str, tuple[str, int, int]] = {}
    between: dict[str, tuple[str, str]] = {}

    for line in lines:
        # A is at 123,456
        if m := re.fullmatch(r"([A-Z]+) is at (\d+),(\d+)$", line):
            absolute[m[1]] = (int(m[2]), int(m[3]))

        # B is +123,-456 from C
        if m := re.fullmatch(
            r"([A-Z]+) is \+?([0-9-]+),\+?([0-9-]+) from ([A-Z]+)", line
        ):
            relative[m[1]] = (m[4], int(m[2]), int(m[3]))

        # C is between A and B
        if m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
            between[m[1]] = (m[2], m[3])

    solved = absolute.copy()
    while True:
        # The symbols we were able to resolve in this loop.
        progress: dict[str, tuple[int, int]] = {}

        # Resolve symbols relative to an already resolved symbol.
        for name, (ref, dx, dy) in relative.items():
            if name not in solved and ref in solved:
                x, y = solved[ref]
                progress[name] = (x + dx, y + dy)

        # Resolve symbols between two already resolved symbols.
        for name, (a, b) in between.items():
            if name not in solved and a in solved and b in solved:
                ax, ay = solved[a]
                bx, by = solved[b]
                progress[name] = ((ax + bx) // 2, (ay + by) // 2)

        # If we can't resolve anymore symbols, we're done.
        if not progress:
            break

        solved.update(progress)

    return solved["SHOVEL"]


@pytest.mark.parametrize(
    "text, expected",
    [
        (
            """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
""",
            (10185, 13797),
        )
    ],
)
def test_part1(text, expected):
    assert part1(text) == expected


def part2(text: str) -> tuple[int, int]:
    # TODO: Reimplement this by hand without using Z3.
    s = Solver()
    symbols = {}

    def get_xy(name: str) -> tuple[Real, Real]:
        if name not in symbols:
            # Use Real instead of Int because some intermediate values can be non-integer.
            symbols[name] = (Real(f"{name}_x"), Real(f"{name}_y"))
        return symbols[name]

    for line in text.splitlines():
        # A is at 123,456
        if m := re.fullmatch(r"([A-Z]+) is at (\d+),(\d+)$", line):
            x, y = get_xy(m[1])
            s.add(x == int(m[2]))
            s.add(y == int(m[3]))

        # A is +123,-456 from B
        if m := re.fullmatch(
            r"([A-Z]+) is \+?([0-9-]+),\+?([0-9-]+) from ([A-Z]+)", line
        ):
            (ax, ay), (bx, by) = get_xy(m[1]), get_xy(m[4])
            s.add(ax == bx + int(m[2]))
            s.add(ay == by + int(m[3]))

        # A is between B and C
        if m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
            (ax, ay), (bx, by), (cx, cy) = get_xy(m[1]), get_xy(m[2]), get_xy(m[3])
            s.add(ax * 2 == bx + cx)
            s.add(ay * 2 == by + cy)

    if s.check() != sat:
        raise ValueError("No solution found.")

    m = s.model()
    x, y = get_xy("X")
    return (m[x].as_long(), m[y].as_long())


@pytest.mark.parametrize(
    "text, expected",
    [
        (
            """
X is between A and B
Y is between C and D
A is +10,+10 from C
B is -10,-10 from D
Y is at 100,100
""",
            (100, 100),
        )
    ],
)
def test_part2(text, expected):
    assert part2(text) == expected


if __name__ == "__main__":
    puzzle = (Path(__file__).parent / "puzzle.txt").read_text()
    print("Part 1:", part1(puzzle))
    print("Part 2:", part2(puzzle))
