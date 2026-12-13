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


def find_n(p: int, base_len: int) -> int:
    lo, hi = 1, p

    while lo < hi:
        mid = (lo + hi) // 2
        end = base_len + mid * (mid + 1) // 2

        if end > p:
            hi = mid
        else:
            lo = mid + 1

    return lo


def char_at(p: int, original: str) -> str:
    base_len = len(original)

    while p >= base_len:
        n = find_n(p, base_len)
        start = base_len + n * (n - 1) // 2
        j = p - start

        p = 2 * n - 2 - j

    return original[p]


def part2(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("Seed:"):
            seed = line.split(":")[1].strip()
        if line.startswith("Password start:"):
            start = 100000000000000 + int(line.split(":")[1].strip())
        if line.startswith("Password length:"):
            length = int(line.split(":")[1].strip())

    password = ""
    for i in range(length):
        password += char_at(start + i - 1, seed)
    return password


if __name__ == "__main__":
    puzzle = (Path(__file__).parent / "puzzle.txt").read_text()
    print("Part 1:", part1(puzzle))
    print("Part 2:", part2(puzzle))
