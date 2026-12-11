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
    return max(distances[p] for p in n)

def get_neighbors_group(grid, n):
    neighbors = list()
    for dx, dy in ((-1, 0), (0, -1), (1, 0), (0, 1)):
        new_positions = set()
        for pos in n:
            nx, ny = pos[0] + dx, pos[1] + dy
            if 0 <= nx < len(grid[0]) and 0 <= ny < len(grid) and grid[ny][nx] != "#":
                new_positions.add((nx, ny))
            else:
                new_positions.add(pos)
        neighbors.append(tuple(new_positions))
    return neighbors

def a_star(grid, start, distances):
    h = heuristic(start, distances)
    queue = [(h, 0, h, start)]
    best = {start: 0}

    while queue:
        f, g, h, current = heapq.heappop(queue)

        if g != best[current]:
            continue

        if h == 0:
            return g

        ng = g + 1

        for neighbor in get_neighbors_group(grid, current):
            if neighbor == current:
                continue

            if ng >= best.get(neighbor, float("inf")):
                continue

            best[neighbor] = ng

            nh = heuristic(neighbor, distances)

            heapq.heappush(queue, (ng + nh, ng, nh, neighbor))

regions = list()
region = list()
for line in input:
    if line == "":
        regions.append(region)
        region = list()
    else:
        region.append(line)
regions.append(region)

total = 1
for region in regions:
    robots = set()
    shelters = set()
    for y in range(len(region)):
        for x in range(len(region[0])):
            if region[y][x] == "@":
                robots.add((x, y))
            elif region[y][x] == "S":
                shelters.add((x, y))
    distances = dict()
    for shelter in shelters:
        distances.update(bfs(region, shelter))
    total *= a_star(region, tuple(robots), distances)

print(total)