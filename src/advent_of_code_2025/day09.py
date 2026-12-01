from itertools import combinations
from pathlib import Path


def parse_input(file: Path) -> list[complex]:
    def parse_row(row: str) -> complex:
        ns = row.split(",")
        return complex(int(ns[0]), int(ns[1]))

    return [parse_row(row) for row in file.read_text().splitlines()]


def area(p1: complex, p2: complex) -> int:
    # +1 because it's a grid
    area = (abs(p2.imag - p1.imag) + 1) * (abs(p2.real - p1.real) + 1)
    return int(area)


def part_one(file: Path) -> int:
    cells = parse_input(file)
    return max(area(*pair) for pair in combinations(cells, 2))


def part_two(file: Path) -> int:
    cells = parse_input(file)

    print(max(i[0] for i in cells))
    print(min(i[0] for i in cells))
    print(max(i[1] for i in cells))
    print(min(i[1] for i in cells))
    return 0
