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


# The 8 ways to place a square grid: 4 rotations, each with or without a flip.
# Each one takes a point (x, y) and returns where it ends up.
SYMMETRIES = [
    lambda x, y: (x, y),  # unchanged
    lambda x, y: (-x, y),  # mirror left/right
    lambda x, y: (x, -y),  # mirror up/down
    lambda x, y: (-x, -y),  # rotate 180°
    lambda x, y: (y, x),  # swap the axes (mirror along the diagonal)
    lambda x, y: (-y, x),  # rotate 90°
    lambda x, y: (y, -x),  # rotate 270°
    lambda x, y: (-y, -x),  # mirror along the other diagonal
]


def part2(
    text: str, anchors: dict[str, tuple[int, int]], target: str
) -> tuple[int, int]:
    wires = parse(text)

    # Step 1: pick three corners to use as reference points.
    #
    # We don't know where any light is, so we build our own map. One corner,
    # `origin`, goes at (0, 0) on that map. Which corner we pick doesn't matter;
    # step 3 fixes up any rotation or flip.
    corners = find_corners(wires)
    origin = corners[0]
    from_origin = manhattan(origin, wires)

    # The other three corners, sorted by distance from `origin`. The two
    # nearest ones share an edge with `origin`. (The opposite corner is the
    # farthest, so we ignore it.)
    #
    #     origin ------- x_corner
    #       |
    #       |
    #     y_corner
    #
    x_corner, y_corner = sorted(corners[1:], key=lambda c: from_origin[c])[:2]
    from_x_corner = manhattan(x_corner, wires)
    from_y_corner = manhattan(y_corner, wires)

    # The length of each edge is just the distance between its two corners.
    width = from_origin[x_corner]  # x_corner sits at (width, 0)
    height = from_origin[y_corner]  # y_corner sits at (0, height)

    # Step 2: work out every light's (x, y) on our own map.
    #
    # On a grid, the BFS distance is the Manhattan distance. For a light
    # at (x, y):
    #
    #     from_origin   = x + y              (origin is at (0, 0))
    #     from_x_corner = (width - x) + y    (x_corner is at (width, 0))
    #
    # Subtract the second from the first and y cancels out:
    #
    #     from_origin - from_x_corner = 2x - width
    #     x = (from_origin - from_x_corner + width) / 2
    #
    # y works the same way, using y_corner instead of x_corner.
    local: dict[str, tuple[int, int]] = {}
    for light in wires:
        x = (from_origin[light] - from_x_corner[light] + width) // 2
        y = (from_origin[light] - from_y_corner[light] + height) // 2
        local[light] = (x, y)

    # Step 3: turn and slide our map until it matches the anchors.
    #
    # Our map has the right shape, but the real grid may be rotated, flipped
    # and shifted compared to it. Try each of the 8 rotations/flips:
    #
    #   a. Rotate/flip the first anchor, then compute the shift that moves it
    #      onto its real position. (One anchor always fits; that's how we
    #      find the shift.)
    #   b. Apply the same rotation/flip and shift to every anchor. If all of
    #      them land on their real positions, this is the right placement.
    #   c. Use that placement on the target.
    first_anchor, (real_x, real_y) = next(iter(anchors.items()))

    # Where light ends up with this rotation/flip and shift.
    def place(
        light: str,
        transform: callable[tuple[int, int], tuple[int, int]],
        shift_x: int,
        shift_y: int,
    ) -> tuple[int, int]:
        x, y = transform(*local[light])
        return (x + shift_x, y + shift_y)

    for transform in SYMMETRIES:
        # a. Find the shift that puts the first anchor in the right place.
        turned_x, turned_y = transform(*local[first_anchor])
        shift = (real_x - turned_x, real_y - turned_y)

        # b. Check every anchor (including the first, which always matches).
        if all(
            place(light, transform, *shift) == pos for light, pos in anchors.items()
        ):
            # c. Found the right placement.
            return place(target, transform, *shift)

    # No placement fits all the anchors, so the input must be inconsistent.
    raise ValueError("Could not align grid with the provided anchors.")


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


@pytest.mark.parametrize(
    "text, coords, target, expected",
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
            {"1": (11, 20), "2": (10, 22), "3": (12, 20)},
            "7",
            (12, 22),
        ),
    ],
)
def test_part2(text, coords, target, expected):
    assert part2(text, coords, target) == expected


if __name__ == "__main__":
    puzzle = (Path(__file__).parent / "puzzle.txt").read_text()
    print("Part 1:", part1(puzzle))
    print(
        "Part 2:", part2(puzzle, {"1": (47, 30), "2": (29, 59), "3": (56, 35)}, "2026")
    )
