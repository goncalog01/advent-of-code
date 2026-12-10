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

def bfs(grid, s, t):
    visited = [s]
    queue = [(s, 0)]

    while queue:
        s = queue.pop(0)
        for n in get_neighbors(grid, s[0]):
            if n in t:
                return s[1] + 1
            if n not in visited:
                queue.append((n, s[1] + 1))
                visited.append(n)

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
    robots = list()
    shelters = list()
    for y in range(len(region)):
        for x in range(len(region[0])):
            if region[y][x] == "@":
                robots.append((x, y))
            elif region[y][x] == "S":
                shelters.append((x, y))
    total_region = 0
    for robot in robots:
        total_region += bfs(region, robot, shelters)
    total *= total_region

print(total)