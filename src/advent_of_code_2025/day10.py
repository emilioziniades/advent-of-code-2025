import sys
from dataclasses import dataclass
from pathlib import Path

from advent_of_code_2025.pathfind import shortest_path


@dataclass
class Machine:
    goal: int
    buttons_binary: list[int]
    buttons: list[list[int]]
    joltages: list[int]

    def neighbours(self, current: int) -> list[int]:
        return [current ^ i for i in self.buttons_binary]

    def joltage_start(self) -> tuple[int, ...]:
        return tuple([0] * len(self.joltages))


def parse_input(file: Path) -> list[Machine]:
    def parse_row(row: str) -> Machine:
        goal, rest = row.replace("[", "").split("]")
        buttons, joltages = rest.replace("}", "").split("{")  # }
        buttons = buttons.strip().split()

        joltages = [int(i) for i in joltages.split(",")]
        buttons_binary = [parse_button_binary(b) for b in buttons]
        buttons = [parse_button(b, len(joltages)) for b in buttons]

        goal = "".join(reversed(goal.replace("#", "1").replace(".", "0")))
        goal = int(goal, base=2)

        return Machine(goal, buttons_binary, buttons, joltages)

    def parse_button(button: str, length: int) -> list[int]:
        # "(1,2,3)" -> [1,2,3]
        indexes = [
            int(i) for i in button.removeprefix("(").removesuffix(")").split(",")
        ]

        return [1 if i in indexes else 0 for i in range(length)]

    def parse_button_binary(button: str) -> int:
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


def dfs(machine: Machine):

    target = scalar_mult(0, list(machine.joltages))

    cache = {}

    # TODO: do everything in tuples to avoid copies, and use indexing to get the head, tail of a tuple
    # TODO: calculate the lower bound correctly
    # TODO: if all this fails then maybe just use gaussian elimination and then search on the smaller subset of free variables
    def recurse(
        buttons: list[list[int]], joltage: list[int], presses: int, depth: int
    ) -> int:
        # print(buttons, joltage, depth)

        if joltage == target:
            return presses

        if not buttons:
            return sys.maxsize

        if any(i < 0 for i in joltage):
            # TODO: this should not happen ever if we have calculated the bounds correctly
            return sys.maxsize

        current = buttons.pop()

        best = sys.maxsize
        # min_p = min_presses(current, joltage)
        min_p = 0
        max_p = max_presses(current, joltage)
        print(min_p, max_p)
        for i in range(min_p, max_p):
            rest_joltage = vector_sub(joltage, scalar_mult(i, current))
            bs = buttons.copy()
            key = cache_key(bs, rest_joltage)

            if key in cache:
                print("CACHE HIT")
                return cache[key]

            cost = recurse(buttons.copy(), rest_joltage, presses + i, depth + 1)

            cache[key] = cost

            best = min(best, cost)
        return best

    def cache_key(
        buttons: list[list[int]], joltage: list[int]
    ) -> tuple[tuple[tuple[int, ...], ...], tuple[int, ...]]:
        return (tuple(tuple(i) for i in sorted(buttons)), tuple(joltage))

    def sort_buttons(buttons: list[list[int]], joltage: list[int]):
        return sorted(buttons, key=lambda b: max_presses(b, joltage))

    def max_presses(button: list[int], joltage: list[int]) -> int:
        return max(i * j for i, j in zip(button, joltage))

    def min_presses(button: list[int], joltage: list[int]) -> int:
        # TODO: not right, need to figure out the min presses from the other buttons
        return min(i * j for i, j in zip(button, joltage))

    # do buttons with fewest possible presses first
    buttons = sort_buttons(machine.buttons, machine.joltages)
    # print(buttons, machine.joltages)

    solution = recurse(buttons, machine.joltages, 0, 0)
    print(f"{solution=}")
    return solution


def scalar_mult(n: int, vector: list[int]):
    return [n * i for i in vector]


def vector_sub(v1: list[int], v2: list[int]):
    assert len(v1) == len(v2)
    return [i - j for i, j in zip(v1, v2)]


def part_two(file: Path):
    machines = parse_input(file)
    return sum(dfs(machine) for machine in machines)


if __name__ == "__main__":
    machine = parse_input(Path("./data/input/day10.txt"))
    print(machine[0])
    print(dfs(machine[0]))
