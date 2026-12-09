from pathlib import Path

import pytest


def part1(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("Seed:"):
            seed = line.split(":")[1].strip()
        if line.startswith("Password start:"):
            start = int(line.split(":")[1].strip())
        if line.startswith("Password length:"):
            length = int(line.split(":")[1].strip())

    step = 0
    while len(seed) < start + length:
        suffix = seed[step : step + step + 1][::-1]
        seed += suffix
        step += 1

    return seed[start - 1 : start - 1 + length]


@pytest.mark.parametrize(
    "text, expected",
    [
        (
            """
Seed: abcde
Password start: 60
Password length: 8""",
            "dceacbed",
        )
    ],
)
def test_part1(text, expected):
    assert part1(text) == expected


def part2(text: str) -> str:
    return ""


if __name__ == "__main__":
    puzzle = (Path(__file__).parent / "puzzle.txt").read_text()
    print("Part 1:", part1(puzzle))
    print("Part 2:", part2(puzzle))
