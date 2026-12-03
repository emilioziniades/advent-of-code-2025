from dataclasses import dataclass
from pathlib import Path

from advent_of_code_2025.pathfind import shortest_path


@dataclass
class Machine:
    goal: int
    buttons: list[int]
    joltages: list[int]

    def neighbours(self, current: int) -> list[int]:
        return [current ^ i for i in self.buttons]


def parse_input(file: Path) -> list[Machine]:
    def parse_row(row: str) -> Machine:
        goal, rest = row.replace("[", "").split("]")
        buttons, joltages = rest.replace("}", "").split("{")  # }

        buttons = [parse_button(b) for b in buttons.strip().split()]
        joltages = [int(i) for i in joltages.split(",")]

        goal = "".join(reversed(goal.replace("#", "1").replace(".", "0")))
        goal = int(goal, base=2)

        return Machine(goal, buttons, joltages)

    def parse_button(button: str) -> int:
        # "(1,2,3)"  -> 1110 (base 2) -> 14 (base 10)
        return sum(
            2 ** int(i) for i in button.removeprefix("(").removesuffix(")").split(",")
        )

    return [parse_row(row) for row in file.read_text().splitlines()]


def part_one(file: Path):
    machines = parse_input(file)
    return sum(
        shortest_path(0, machine.goal, machine.neighbours) for machine in machines
    )
