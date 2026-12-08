import math
from collections import Counter
from pathlib import Path

import pytest


def part1(text: str) -> int:
    counts = Counter(int(line) for line in text.split())
    return math.prod([value for value, _ in counts.most_common(3)])


@pytest.mark.parametrize(
    "text, expected",
    [
        (
            """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""",
            186276,
        ),
    ],
)
def test_part1(text, expected):
    assert part1(text) == expected


def part2(text: str) -> int:
    counts = Counter(int(line) for line in text.split())
    return math.prod(value for value, _ in counts.most_common()[-3:])


@pytest.mark.parametrize(
    "text, expected",
    [
        (
            """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""",
            193050,
        ),
    ],
)
def test_part2(text, expected):
    assert part2(text) == expected


if __name__ == "__main__":
    puzzle = (Path(__file__).parent / "puzzle.txt").read_text()
    print("Part 1:", part1(puzzle))
    print("Part 2:", part2(puzzle))
