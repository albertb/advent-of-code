from collections import defaultdict, deque
from pathlib import Path

import pytest


def parse(text: str) -> dict[str, set[str]]:
    wires: dict[str, set[str]] = defaultdict(set)
    for line in [line for line in text.splitlines() if line]:
        src, dsts = line.split("-")
        for dst in dsts.split(","):
            wires[src].add(dst)
            wires[dst].add(src)

    return wires


def find_corners(wires: dict[str, set[str]]) -> list[str]:
    # Corner lights are those with exactly 2 neighbours.
    return [k for (k, v) in wires.items() if len(v) == 2]


def manhattan(start: str, wires: dict[str, set[str]]) -> dict[str, int]:
    distance = {start: 0}
    queue = deque([start])

    while queue:
        curr = queue.popleft()
        step = distance[curr] + 1
        for neighbour in wires[curr]:
            if neighbour in distance:
                continue
            distance[neighbour] = step
            queue.append(neighbour)

    return distance


def part1(text: str) -> int:
    # Parse the wires.
    wires = parse(text)

    # Find the corners.
    corners = find_corners(wires)

    # Manhattan distance from each of the corners.
    distances: list[dict[str, int]] = []
    for corner in corners:
        distances.append(manhattan(corner, wires))

    # The center light has equal manhattan distance to every corner.
    common = set.intersection(*(set(d.items()) for d in distances))
    return next(iter(common))[0]


def part2(text: str) -> int:
    return -1


@pytest.mark.parametrize(
    "text, expected",
    [
        (
            """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""",
            "6",
        ),
    ],
)
def test_part1(text, expected):
    assert part1(text) == expected


if __name__ == "__main__":
    puzzle = (Path(__file__).parent / "puzzle.txt").read_text()
    print("Part 1:", part1(puzzle))
    print("Part 2:", part2(puzzle))
