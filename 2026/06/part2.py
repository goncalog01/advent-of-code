import itertools
import numpy as np

with open("input.txt", "r") as f:
    input = f.read().splitlines()

def bfs(graph, s, t = 2026):
    visited = {s}
    queue = [(s, 0)]
    while len(queue) > 0:
        curr = queue.pop(0)
        for light in graph[curr[0]]:
            if light == t:
                return curr[1] + 1
            if light not in visited:
                queue.append((light, curr[1] + 1))
                visited.add(light)

def manhattan_trilateration(anchors, distances):

    anchors = np.asarray(anchors, dtype=float)
    distances = np.asarray(distances, dtype=float)

    n = len(anchors)
    solutions = []

    for signs in itertools.product([-1, 1], repeat=2*n):

        A = []
        b = []

        for i in range(n):
            sx = signs[2*i]
            sy = signs[2*i + 1]

            xi, yi = anchors[i]
            di = distances[i]

            A.append([sx, sy])
            b.append(di + sx*xi + sy*yi)

        A = np.array(A)
        b = np.array(b)

        if np.linalg.matrix_rank(A) < 2:
            continue

        position, _, _, _ = np.linalg.lstsq(A, b, rcond=None)

        x, y = position

        calculated = np.abs(anchors[:, 0] - x) + \
                     np.abs(anchors[:, 1] - y)

        if np.allclose(calculated, distances):
            if not any(np.allclose(position, s) for s in solutions):
                solutions.append(position)

    return [tuple(s) for s in solutions]

grid = dict()
for line in input:
    light_id, neighbors = line.split("-")
    if int(light_id) not in grid:
        grid[int(light_id)] = set()
    for neighbor_id in neighbors.split(","):
        if int(neighbor_id) not in grid:
            grid[int(neighbor_id)] = set()
        grid[int(light_id)].add(int(neighbor_id))
        grid[int(neighbor_id)].add(int(light_id))

anchors_ids = {1, 2, 3}

anchors = [
    (47,30),
    (29,59),
    (56,35)
]

distances = [
    bfs(grid, 1),
    bfs(grid, 2),
    bfs(grid, 3)
]

while len(solutions := manhattan_trilateration(anchors, distances)) > 1:
    for light in grid:
        if light not in anchors_ids:
            l_distances = [
                bfs(grid, 1, t=light),
                bfs(grid, 2, t=light),
                bfs(grid, 3, t=light)
            ]

            l_solutions = manhattan_trilateration(anchors, l_distances)

            if len(l_solutions) == 1:
                anchors_ids.add(light)
                anchors.append((round(l_solutions[0][0]), round(l_solutions[0][1])))
                distances.append(bfs(grid, light))
                break

print(f"{round(solutions[0][0])},{round(solutions[0][1])}")