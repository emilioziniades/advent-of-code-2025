from itertools import combinations, pairwise
from pathlib import Path


def parse_input(file: Path) -> list[complex]:
    def parse_row(row: str) -> complex:
        ns = row.split(",")
        return complex(int(ns[0]), int(ns[1]))

    return [parse_row(row) for row in file.read_text().splitlines()]


def part_one(file: Path) -> int:
    cells = parse_input(file)
    return max(Rectangle._area(*pair) for pair in combinations(cells, 2))


def part_two(file: Path) -> int:
    # find all the areas, sort descending and then return the first valid one
    # to check if a rectangle is fully inside the polygon we must ensure
    # (i) no overlaps with the polygon edge and
    # (ii) it is in-fact inside and not outside the polygon.
    # We can do AABB for (i) and an odd-even raycasting for (ii)u
    cells = parse_input(file)
    edges = [Rectangle(r) for r in pairwise(cells + cells[:1])]
    rectangles = [Rectangle(r) for r in combinations(cells, 2)]

    # return the first valid rectangle
    for rectangle in sorted(rectangles, key=lambda r: r.area, reverse=True):
        if valid(rectangle, edges):
            return rectangle.area

    assert False, "at least one rectangle should be valid"


class Rectangle:
    p1: complex
    p2: complex
    min_x: float
    max_x: float
    min_y: float
    max_y: float
    area: int
    center: complex

    def __init__(self, rectangle: tuple[complex, complex]):
        self.p1, self.p2 = rectangle
        self.x_min, self.x_max, self.y_min, self.y_max = Rectangle._bounding_box(
            rectangle
        )
        self.area = Rectangle._area(*rectangle)
        self.center = Rectangle._center(rectangle)

    def _bounding_box(
        rectangle: tuple[complex, complex],
    ) -> tuple[float, float, float, float]:
        p1, p2 = rectangle
        x_min = min(p1.real, p2.real)
        x_max = max(p1.real, p2.real)
        y_min = min(p1.imag, p2.imag)
        y_max = max(p1.imag, p2.imag)

        return (x_min, x_max, y_min, y_max)

    def _area(p1: complex, p2: complex) -> int:
        # +1 because it's a grid
        area = (abs(p2.imag - p1.imag) + 1) * (abs(p2.real - p1.real) + 1)
        return int(area)

    def _center(rectangle: tuple[complex, complex]) -> complex:
        p1, p2 = rectangle
        return (p1 + p2) / 2


def valid(rectangle: Rectangle, edges: list[Rectangle]):
    return not any(overlaps(rectangle, edge) for edge in edges) and is_inside(
        rectangle.center, edges
    )


# axis-aligned bounding box intersection
# treat an edge as a rectangle with either 0 height or 0 width, i.e. a line
# def overlaps(shape1: tuple[complex, complex], shape2: tuple[complex, complex]) -> bool:
def overlaps(r1: Rectangle, r2: Rectangle) -> bool:
    # strict inequality because equality does not imply overlap in a grid
    return (
        r1.x_max > r2.x_min
        and r1.x_min < r2.x_max
        and r1.y_max > r2.y_min
        and r1.y_min < r2.y_max
    )


def is_inside(p: complex, edges: list[Rectangle]) -> bool:
    x, y = p.real, p.imag

    # Ray cast from a point inside the rectangle (p) and count crossings
    crossings = 0
    for edge in edges:
        if x == edge.p1.real and x == edge.p2.real and edge.y_min <= y <= edge.y_max:
            # on vertical edge
            return True

        if y == edge.p1.imag and y == edge.p2.imag and edge.x_min <= x <= edge.x_max:
            # on  horizontal edge
            return True

        if edge.p1.real != edge.p2.real:
            # we are on a horizontal edge
            continue

        if x >= edge.p1.real:
            # haven't reached point yet
            continue

        # half-open interval to account for crossing along horizontal edge
        if edge.y_min <= y < edge.y_max:
            crossings += 1

    # even number of crossings == outside, odd number of crossings == inside
    return crossings % 2 != 0
