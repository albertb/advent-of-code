import re
from pathlib import Path

import pytest


def part1(text: str) -> tuple[int, int]:
    # Parse the input.
    anchors: dict[str, tuple[int, int]] = {}
    for line in [line for line in text.splitlines() if line]:
        if m := re.fullmatch(r"([A-Z]+) is at (\d+),(\d+)$", line):
            anchors[m.group(1)] = (int(m.group(2)), int(m.group(3)))

    # TODO parse anchors
    # TODO try parse relatives
    # TODO if any anchors added, loop again

    print(anchors)
    return (-1, -1)


def part2(text: str) -> tuple[int, int]:
    return (-1, -1)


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


if __name__ == "__main__":
    puzzle = (Path(__file__).parent / "puzzle.txt").read_text()
    print("Part 1:", part1(puzzle))
    print("Part 2:", part2(puzzle))
