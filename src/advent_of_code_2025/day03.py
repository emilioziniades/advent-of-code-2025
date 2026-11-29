from pathlib import Path


def parse_input(file: Path) -> list[list[int]]:
    return [list(map(int, row)) for row in file.read_text().splitlines()]


def part_one(file: Path) -> int:
    return sum(max_joltage(bank, 2) for bank in parse_input(file))


def part_two(file: Path) -> int:
    return sum(max_joltage(bank, 12) for bank in parse_input(file))


def max_joltage(bank: list[int], depth) -> int:
    # instead of finding all joltages and then finding the max,
    # start with the max, going down, and stop searching when a joltage is found.
    # this is guaranteed to be the max joltage
    def recurse(bank: list[int], depth: int) -> int | None:
        for n in range(9, 0, -1):
            p = index(bank, n)

            if p is None:
                continue

            if depth == 1:
                return n

            n_next = recurse(bank[p + 1 :], depth - 1)

            if n_next is None:
                continue

            return (10 ** (depth - 1) * n) + n_next

    joltage = recurse(bank, depth)
    assert joltage is not None
    return joltage


def index(l: list[int], n: int) -> int | None:
    try:
        return l.index(n)
    except ValueError:
        return None
