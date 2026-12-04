import itertools
from pathlib import Path


def count_colors(barcode: str) -> int:
    """Returns the number of distinct colors in barcode."""
    return len({char for char in barcode if char != "?"})


def shortest_pattern(barcode: str) -> int:
    """Returns the shortest pattern that can print this barcode."""
    for n in itertools.count(max(count_colors(barcode), 1)):
        if can_print(barcode, n):
            return n


def can_print(barcode: str, n: int) -> bool:
    """Returns whether barcode can be printed by a pattern of length n."""
    for start in range(n):
        color = "?"
        for i in range(start, len(barcode), n):
            match barcode[i]:
                case "?":
                    # Any color works here.
                    pass
                case _ if color == "?":
                    # We need to use this color going forward.
                    color = barcode[i]
                case c if c != color:
                    # The color doesn't match the pattern, try a longer pattern.
                    return False
    return True


def part1(text: str) -> int:
    return sum(shortest_pattern(barcode) for barcode in text.splitlines())


def part2(text: str) -> int:
    return shortest_pattern("".join(text.splitlines()))


if __name__ == "__main__":
    puzzle = (Path(__file__).parent / "puzzle.txt").read_text()
    print("Part 1:", part1(puzzle))
    print("Part 2:", part2(puzzle))
