import heapq

with open("input.txt", "r") as f:
    input = f.read().splitlines()

def get_neighbors(grid, n):
    x, y = n
    neighbors = list()
    for dx, dy in ((-1, 0), (0, -1), (1, 0), (0, 1)):
        nx, ny = x + dx, y + dy
        if 0 <= nx < len(grid[0]) and 0 <= ny < len(grid) and grid[ny][nx] != "#":
            neighbors.append((nx, ny))
    return neighbors

def bfs(grid, s):
    visited = {s : 0}
    queue = [(s, 0)]

    while queue:
        s = queue.pop(0)
        for n in get_neighbors(grid, s[0]):
            if n not in visited:
                queue.append((n, s[1] + 1))
                visited[n] = s[1] + 1

    return visited

def heuristic(n, distances):
    total = 0
    for pos in n:
        total += distances[pos]
    return total

def a_star(start, goal, distances):
    open_list = []
    closed_list = []
    g = 0
    h = heuristic(start, distances)
    f = g + h
    heapq.heappush(open_list, (f, g, h, start))

    while open_list:
        f, g, h, current = heapq.heappop(open_list)

        if current == goal:
            return g

        closed_list.append(current)

        for neighbor in get_neighbors_group(current):
            if neighbor in closed_list:
                continue

            tentative_g = g + 1

            for (n_f, n_g, n_h, n) in open_list:
                if n == neighbor:
                    if tentative_g < n_g:
                        heapq.heappush(open_list, (tentative_g + n_h, tentative_g, n_h, n))
                    break
            else:
                n_h = heuristic(neighbor, distances)
                heapq.heappush(open_list, (tentative_g + n_h, tentative_g, n_h, neighbor))

regions = list()
region = list()
for line in input:
    if line == "":
        regions.append(region)
        region = list()
    else:
        region.append(line)
regions.append(region)

