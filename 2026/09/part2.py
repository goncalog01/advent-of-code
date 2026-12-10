with open("input.txt", "r") as f:
    input = f.read().splitlines()

def still_damaged(grid):
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == ".":
                return True
    return False

def trace(grid):
    queue = set()
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == ".":
                queue.add((x, y))

    while queue:
        x, y = queue.pop()
        if grid[y][x] != ".":
            continue

        traces = candidates(grid, x, y)
        if len(traces) == 1:
            grid[y] = grid[y][:x] + traces.pop() + grid[y][x+1:]
            for dir in neighbors:
                nx, ny = x + neighbors[dir]["coords"][0], y + neighbors[dir]["coords"][1]
                if 0 <= nx < len(grid[0]) and 0 <= ny < len(grid) and grid[ny][nx] == ".":
                    queue.add((nx, ny))

def statuses(grid, x, y):
    status = dict()
    for dir in neighbors:
        nx, ny = x + neighbors[dir]["coords"][0], y + neighbors[dir]["coords"][1]
        if not (0 <= nx < len(grid[0]) and 0 <= ny < len(grid)) or grid[ny][nx] == "#" or grid[ny][nx] in neighbors[dir]["blocked"]:
            status[dir] = "blocked"
        elif grid[ny][nx] == ".":
            status[dir] = "damaged"
        else:
            status[dir] = "traced"
    return status

def looped(grid, x, y, dir, ex, ey):
    dx, dy = neighbors[dir]["coords"]
    traces = 2

    while (x, y) != (ex, ey):
        traces += 1
        # left, above, right, below
        match (dx, dy, grid[y][x]):
            case (_, diry, "|" | "L" | "J") if diry != 1:
                dx, dy = neighbors["above"]["coords"]
                x, y = x + dx, y + dy
            case (_, diry, "|" | "F" | "7") if diry != -1:
                dx, dy = neighbors["below"]["coords"]
                x, y = x + dx, y + dy
            case (dirx, _, "-" | "7" | "J") if dirx != 1:
                dx, dy = neighbors["left"]["coords"]
                x, y = x + dx, y + dy
            case (dirx, _, "-" | "F" | "L") if dirx != -1:
                dx, dy = neighbors["right"]["coords"]
                x, y = x + dx, y + dy
            case _:
                break

    not_blocked = 0
    for j in range(len(grid)):
        for i in range(len(grid[0])):
            if grid[j][i] != "#":
                not_blocked += 1

    return x == ex and y == ey and traces < not_blocked

def candidates(grid, x, y):
    if grid[y][x] == ".":
        area = statuses(grid, x, y)

        for dir in area:
            if area[dir] != "traced":
                continue

            sx, sy = neighbors[dir]["coords"]
            for edir in neighbors:
                if dir != edir and looped(grid, x + sx, y + sy, dir, x + neighbors[edir]["coords"][0], y + neighbors[edir]["coords"][1]):
                    area[edir] = "blocked"

        if list(area.values()).count("blocked") >= 3 or list(area.values()).count("traced") >= 3:
            return set()
        elif (area["left"] == "blocked" and area["above"] == "blocked") or (area["right"] == "traced" and area["below"] == "traced"):
            return {"F"}
        elif (area["above"] == "blocked" and area["right"] == "blocked") or (area["left"] == "traced" and area["below"] == "traced"):
            return {"7"}
        elif (area["right"] == "blocked" and area["below"] == "blocked") or (area["left"] == "traced" and area["above"] == "traced"):
            return {"J"}
        elif (area["left"] == "blocked" and area["below"] == "blocked") or (area["above"] == "traced" and area["right"] == "traced"):
            return {"L"}
        elif (area["left"] == "blocked" and area["right"] == "blocked") or (area["above"] == "traced" and area["below"] == "traced"):
            return {"|"}
        elif (area["above"] == "blocked" and area["below"] == "blocked") or (area["left"] == "traced" and area["right"] == "traced"):
            return {"-"}

    return set()

neighbors = {
    "above" : {
        "coords" : (0, -1),
        "blocked" : ("#", "-", "L", "J")
    },
    "below" : {
        "coords" : (0, 1),
        "blocked" : ("#", "-", "F", "7")
    },
    "left" : {
        "coords" : (-1, 0),
        "blocked" : ("#", "|", "7", "J")
    },
    "right" : {
        "coords" : (1, 0),
        "blocked" : ("#", "|", "F", "L")
    }
}

time = {
    "|" : 2,
    "-" : 3,
    "F" : 5,
    "7" : 7,
    "L" : 11,
    "J" : 13
}

def get_trace(dir1, dir2):
    match (dir1, dir2):
        case ("left", "right") | ("right", "left"):
            return "-"
        case ("above", "below") | ("below", "above"):
            return "|"
        case ("above", "right") | ("right", "above"):
            return "L"
        case ("above", "left") | ("left", "above"):
            return "J"
        case ("below", "right") | ("right", "below"):
            return "F"
        case ("below", "left") | ("left", "below"):
            return "7"

changed = True
while changed:
    changed = False
    for y in range(len(input)):
        for x in range(len(input[0])):
            if input[y][x] != ".":
                continue
            open = dict()
            for neighbor in neighbors:
                nx, ny = x + neighbors[neighbor]["coords"][0], y + neighbors[neighbor]["coords"][1]
                if 0 <= nx < len(input[0]) and 0 <= ny < len(input) and input[ny][nx] not in neighbors[neighbor]["blocked"]:
                    open[neighbor] = input[ny][nx]
            incoming = list()
            not_obstructed = list()
            for dir in open:
                if open[dir] == ".":
                    not_obstructed.append(dir)
                else:
                    incoming.append(dir)
            if len(incoming) == 2:
                input[y] = input[y][:x] + get_trace(incoming[0], incoming[1]) + input[y][x+1:]
                changed = True
            elif len(incoming) == 1 and len(not_obstructed) == 1:
                input[y] = input[y][:x] + get_trace(incoming[0], not_obstructed[0]) + input[y][x+1:]
                changed = True
            elif len(incoming) == 0 and len(not_obstructed) == 2:
                input[y] = input[y][:x] + get_trace(not_obstructed[0], not_obstructed[1]) + input[y][x+1:]
                changed = True

while still_damaged(input):
    trace(input)

microseconds = 0
for y in range(len(input)):
    for x in range(len(input[0])):
        if input[y][x] == "." or input[y][x] == "#":
            continue
        microseconds += time[input[y][x]] * (1 + y + x * 1000)

print(microseconds)