from pathlib import Path

import pytest


def part1(text: str) -> int:
    x, y = 0, 0
    dx, dy = 1, 0

    for turn in map(str.strip, text.split(",")):
        if turn[0] == "R":
            dx, dy = dy, -dx
        else:
            dx, dy = -dy, dx

        distance = int(turn[1:])
        x += distance * dx
        y += distance * dy

    return abs(x) + abs(y)


@pytest.mark.parametrize(
    "text, expected",
    [
        ("R2, L3", 5),
        ("R2, R2, R2", 2),
        ("R5, L5, R5, R3", 12),
    ],
)
def test_part1(text, expected):
    assert part1(text) == expected


def part2(text: str) -> int:
    x, y = 0, 0
    dx, dy = 1, 0
    visited = {(x, y)}

    for turn in map(str.strip, text.split(",")):
        if turn[0] == "R":
            dx, dy = dy, -dx
        else:
            dx, dy = -dy, dx

        for _ in range(int(turn[1:])):
            x, y = x + dx, y + dy
            if (x, y) in visited:
                return abs(x) + abs(y)
            visited.add((x, y))

    raise ValueError("No location visited twice.")


@pytest.mark.parametrize(
    "text, expected",
    [
        ("R8, R4, R4, R8", 4),
    ],
)
def test_part2(text, expected):
    assert part2(text) == expected


if __name__ == "__main__":
    puzzle = (Path(__file__).parent / "puzzle.txt").read_text()
    print("Part 1:", part1(puzzle))
    print("Part 2:", part2(puzzle))
