from itertools import combinations, pairwise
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
    # we check every possible rectangle. for every rectangle, if it is not fully inside the polygon (see A below) then reject it. Calculate it's area. Find the max area
    # A. To check if a rectangle is fully inside the polygon we must ensure (i) no overlaps with the polygon edge and (ii) it is in-fact inside and not outside the polygon. We can do AABB for (i) and an odd-even raycasting for (ii)u
    cells = parse_input(file)
    edges = list(pairwise(cells + cells[:1]))
    rectangles = list(combinations(cells, 2))

    max_area = 0

    for rectangle in rectangles:
        p1, p2 = rectangle
        if valid(rectangle, edges):
            max_area = max(max_area, area(p1, p2))

    return max_area


def valid(rectangle: tuple[complex, complex], edges: list[tuple[complex, complex]]):
    no_overlaps = all(not overlaps(rectangle, edge) for edge in edges)
    inside = is_inside(center(rectangle), edges)
    return no_overlaps and inside


def overlaps(rectangle: tuple[complex, complex], edge: tuple[complex, complex]) -> bool:
    # TODO: implement this with AABB
    return False


def is_inside(p: complex, edges: list[tuple[complex, complex]]) -> bool:
    # TODO: implement this with 1D raycasting and half-open intervals
    return False


def center(rectangle: tuple[complex, complex]) -> complex:
    p1, p2 = rectangle
    return complex(
        (max(p1.real, p2.real) - min(p1.real, p2.real)) // 2,
        (max(p1.imag, p2.imag) - min(p1.imag, p2.imag)) // 2,
    )
