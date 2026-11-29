from pathlib import Path


def to_grid(file: Path) -> dict[complex, str]:
    return {
        complex(x, y): cell
        for y, row in enumerate(file.read_text().splitlines())
        for x, cell in enumerate(row)
    }


def neighbours(pos: complex) -> list[complex]:
    return [pos + complex(dx, dy) for dx in [1, 0, -1] for dy in [1, 0, -1] if dx or dy]
