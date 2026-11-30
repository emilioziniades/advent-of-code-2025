import math
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass
from math import sqrt
from pathlib import Path
from typing import Self


@dataclass(order=True, frozen=True)
class Point3:
    x: int
    y: int
    z: int

    def distance(self, other: Self) -> float:
        return sqrt(
            (self.x - other.x) ** 2 + (self.y - other.y) ** 2 + (self.z - other.z) ** 2
        )


def parse_input(file: Path) -> list[Point3]:
    return [Point3(*map(int, row.split(","))) for row in file.read_text().splitlines()]


def part_one_outer(max_connections: int) -> Callable[[Path], int]:
    def part_one(file: Path) -> int:
        boxes = parse_input(file)
        circuit = build_circuits(boxes, max_connections)
        clusters = connected_components(circuit)
        cluster_sizes = sorted((len(cluster) for cluster in clusters), reverse=True)
        return math.prod(cluster_sizes[:3])

    return part_one


# find connected components using dfs and a visited list
def connected_components[T](graph: dict[T, set[T]]) -> list[set[T]]:
    seen = set()
    components = []

    def dfs(item: T, component: set[T]):
        seen.add(item)
        component.add(item)
        for v in graph[item]:
            if v not in seen:
                dfs(v, component)

    for item in graph:
        if item not in seen:
            component = set()
            dfs(item, component)
            components.append(component)

    return components


def build_circuits(
    boxes: list[Point3], max_connections: int
) -> dict[Point3, set[Point3]]:

    # pairwise distances for all box pairs
    distances: dict[tuple[Point3, Point3], float] = {}

    for b1 in boxes:
        for b2 in boxes:
            if b1 == b2:
                continue

            pair = (min(b1, b2), max(b1, b2))
            distance = b1.distance(b2)
            distances[pair] = distance

    # take n closest boxes
    ordered_distances = sorted(distances.items(), key=lambda x: x[1])
    ordered_distances = ordered_distances[:max_connections]

    # connect the boxes
    circuit = defaultdict(set)

    for (box1, box2), _ in ordered_distances:
        circuit[box1].add(box2)
        circuit[box2].add(box1)

    return circuit
