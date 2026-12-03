from collections import deque
from collections.abc import Callable


# BFS
def shortest_path[T](start: T, end: T, neighbours: Callable[[T], list[T]]) -> int:
    frontier = deque([start])
    came_from = {start: None}

    while frontier:
        current = frontier.pop()

        if current == end:
            break

        for next in neighbours(current):
            if next not in came_from:
                frontier.appendleft(next)
                came_from[next] = current

    print(start, end, came_from)

    # recreate path
    current = end
    path = []
    while current != start and current:
        path.append(current)
        current = came_from[current]

    return len(path)
