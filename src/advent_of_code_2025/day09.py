from itertools import combinations
from pathlib import Path

type Point = tuple[int, int]


def parse_input(file: Path) -> list[Point]:
    def parse_row(row: str) -> Point:
        ns = row.split(",")
        return (int(ns[0]), int(ns[1]))

    return [parse_row(row) for row in file.read_text().splitlines()]


def area(p1: Point, p2: Point) -> int:
    x1, y1 = p1
    x2, y2 = p2
    # +1 because it's a grid
    area = (abs(y2 - y1) + 1) * (abs(x2 - x1) + 1)
    return area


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
