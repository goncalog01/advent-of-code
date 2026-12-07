with open("input.txt", "r") as f:
    input = f.read().splitlines()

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

while True:
    full_neighbors = set()
    for light in grid:
        if len(grid[light]) == 4:
            full_neighbors.add(light)

    if len(full_neighbors) == 1:
        print(full_neighbors.pop())
        break

    for light in list(grid.keys()):
        if light not in full_neighbors:
            del grid[light]
            for n_light in grid:
                if light in grid[n_light]:
                    grid[n_light].remove(light)