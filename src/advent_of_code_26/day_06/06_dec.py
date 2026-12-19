# Advent of Code 2026 - day 6

import re
from collections import deque
from pathlib import Path

with open(Path(__file__).parent / "input.txt", encoding="utf-8") as file:
    graph = {}

    for line in file:
        line = line.strip()
        if not line:
            continue

        light_id, connected_ids = re.split(r"-", line, maxsplit=1)

        neighbors = [
            int(neighbor)
            for neighbor in re.split(r",", connected_ids)
        ]

        light_id = int(light_id)
        graph.setdefault(light_id, []).extend(neighbors)

        for neighbor in neighbors:
            graph.setdefault(neighbor, []).append(light_id)

# Part 1 (with Ai)
def eccentricity(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        light_id = queue.popleft()

        for neighbor in graph[light_id]:
            if neighbor not in distances:
                distances[neighbor] = distances[light_id] + 1
                queue.append(neighbor)

    return max(distances.values())


middle = min(graph, key=eccentricity)
# print(middle)


# Part 2 (Ai)
def distances(start):
    result = {start: 0}
    queue = deque([start])

    while queue:
        light_id = queue.popleft()

        for neighbor in graph[light_id]:
            if neighbor not in result:
                result[neighbor] = result[light_id] + 1
                queue.append(neighbor)

    return result


anchors = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}

corners = [node for node, neighbors in graph.items() if len(neighbors) == 2]
side_length = int(len(graph) ** 0.5)
side_distance = side_length - 1
solutions = set()

for corner_0 in corners:
    distance_0 = distances(corner_0)
    adjacent_corners = [
        corner
        for corner in corners
        if corner != corner_0
        and distance_0[corner] == side_distance
    ]

    if len(adjacent_corners) != 2:
        continue

    for corner_1, corner_2 in (
        (adjacent_corners[0], adjacent_corners[1]),
        (adjacent_corners[1], adjacent_corners[0]),
    ):
        distance_1 = distances(corner_1)
        distance_2 = distances(corner_2)
        relative_coordinates = {}
        valid_grid = True

        for node in graph:
            x_numerator = distance_0[node] + distance_2[node] - side_distance
            y_numerator = distance_0[node] + distance_1[node] - side_distance

            if x_numerator % 2 or y_numerator % 2:
                valid_grid = False
                break

            relative_coordinates[node] = (
                x_numerator // 2,
                y_numerator // 2,
            )

        if not valid_grid:
            continue

        anchor_x, anchor_y = anchors[1]
        relative_x, relative_y = relative_coordinates[1]
        offset = (anchor_x - relative_x, anchor_y - relative_y)

        absolute_2 = (
            relative_coordinates[2][0] + offset[0],
            relative_coordinates[2][1] + offset[1],
        )
        absolute_3 = (
            relative_coordinates[3][0] + offset[0],
            relative_coordinates[3][1] + offset[1],
        )

        if absolute_2 == anchors[2] and absolute_3 == anchors[3]:
            relative_2026 = relative_coordinates[2026]
            solutions.add((
                relative_2026[0] + offset[0],
                relative_2026[1] + offset[1],
            ))

print(solutions)
