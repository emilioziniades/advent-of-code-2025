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
    cells = parse_input(file)

    red_cells = set(cells)
    green_cells = set()

    # fill in outline
    for p1, p2 in pairwise(cells + cells[:1]):
        if p1.real == p2.real:
            green_cells.update(
                complex(p1.real, i)
                for i in range(
                    int(min(p1.imag, p2.imag)) + 1, int(max(p1.imag, p2.imag))
                )
            )
        elif p1.imag == p2.imag:
            green_cells.update(
                {
                    complex(i, p1.imag)
                    for i in range(
                        int(min(p1.real, p2.real)) + 1, int(max(p1.real, p2.real))
                    )
                }
            )
        else:
            raise ValueError(f"p1 {p1} and p2 {p2} don't share a row or column")

    # fill in inner cells
    max_x = max(i.real for i in cells)
    max_y = max(i.imag for i in cells)

    for x in range(int(max_x) + 1):
        pass

    print(max_x, max_y)

    print(len(red_cells))
    print(len(green_cells))

    # we need to figure out how a way to intelligently rule out squares.
    # so we need to answer the question "what is NOT a valid square"?
    # A valid square is one where all its cells are are red or green
    # The naive way is: construct a set of all the red and green cells
    # (how would you even begin to do that ... you would need to figure out the outer loop and have logic for "this is inside that loop")
    # there must be a more elegant, geometric approach to this that I am missing...

    # print(max(i[0] for i in cells))
    # print(min(i[0] for i in cells))
    # print(max(i[1] for i in cells))
    # print(min(i[1] for i in cells))
    return 0
