from pathlib import Path


def parse_input(file: Path) -> set[complex]:
    # we can omit empty cells and just use a set
    return {
        complex(x, y)
        for y, row in enumerate(file.read_text().splitlines())
        for x, cell in enumerate(row)
        if cell == "@"
    }


def part_one(file: Path) -> int:
    return len(removable_items(parse_input(file)))


def part_two(file: Path) -> int:
    grid = parse_input(file)

    total = 0

    while True:
        removables = removable_items(grid)
        n_removables = len(removables)

        if n_removables == 0:
            break

        grid.difference_update(removables)

        total += n_removables

    return total


def removable_items(grid: set[complex]) -> list[complex]:
    return [pos for pos in grid if can_remove(pos, grid)]


def can_remove(pos: complex, grid: set[complex]) -> bool:
    return len([neighbour for neighbour in neighbours(pos) if neighbour in grid]) < 4


def neighbours(pos: complex) -> list[complex]:
    return [pos + complex(dx, dy) for dx in [1, 0, -1] for dy in [1, 0, -1] if dx or dy]
