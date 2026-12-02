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
    # find all the areas, sort descending and then return the first valid one
    # to check if a rectangle is fully inside the polygon we must ensure
    # (i) no overlaps with the polygon edge and
    # (ii) it is in-fact inside and not outside the polygon.
    # We can do AABB for (i) and an odd-even raycasting for (ii)u
    cells = parse_input(file)
    edges = list(pairwise(cells + cells[:1]))
    rectangles = list(combinations(cells, 2))

    rectangles_by_area = sorted(
        [(area(*pair), pair) for pair in rectangles],
        key=lambda x: x[0],
        reverse=True,
    )

    # return the first valid rectangle
    for rectangle_area, rectangle in rectangles_by_area:
        if valid(rectangle, edges):
            return rectangle_area

    assert False, "at least one rectangle should be valid"


def valid(rectangle: tuple[complex, complex], edges: list[tuple[complex, complex]]):
    has_overlaps = any(overlaps(rectangle, edge) for edge in edges)
    inside = is_inside(center(rectangle), edges)
    return not has_overlaps and inside


# axis-aligned bounding box intersection
# treat an edge as a rectangle with either 0 height or 0 width, i.e. a line
def overlaps(shape1: tuple[complex, complex], shape2: tuple[complex, complex]) -> bool:
    s1_x_min = min(shape1[0].real, shape1[1].real)
    s1_x_max = max(shape1[0].real, shape1[1].real)
    s1_y_min = min(shape1[0].imag, shape1[1].imag)
    s1_y_max = max(shape1[0].imag, shape1[1].imag)

    s2_x_min = min(shape2[0].real, shape2[1].real)
    s2_x_max = max(shape2[0].real, shape2[1].real)
    s2_y_min = min(shape2[0].imag, shape2[1].imag)
    s2_y_max = max(shape2[0].imag, shape2[1].imag)

    # strict inequality because equality does not imply overlap in a grid
    return (
        s1_x_max > s2_x_min
        and s1_x_min < s2_x_max
        and s1_y_max > s2_y_min
        and s1_y_min < s2_y_max
    )


def is_inside(p: complex, edges: list[tuple[complex, complex]]) -> bool:
    x, y = p.real, p.imag

    # Ray cast from a point inside the rectangle (p) and count crossings
    crossings = 0
    for e1, e2 in edges:
        x_min = min(e1.real, e2.real)
        x_max = max(e1.real, e2.real)
        y_min = min(e1.imag, e2.imag)
        y_max = max(e1.imag, e2.imag)

        if x == e1.real and x == e2.real and y_min <= y <= y_max:
            # on vertical edge
            return True

        if y == e1.imag and y == e2.imag and x_min <= x <= x_max:
            # on  horizontal edge
            return True

        if e1.real != e2.real:
            # we are on a horizontal edge
            continue

        if x >= e1.real:
            # haven't reached point yet
            continue

        # half-open interval to account for crossing along horizontal edge
        if y_min <= y < y_max:
            crossings += 1

    # even number of crossings == outside, odd number of crossings == inside
    return crossings % 2 != 0


def center(rectangle: tuple[complex, complex]) -> complex:
    p1, p2 = rectangle
    return (p1 + p2) / 2
