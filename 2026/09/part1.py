with open("input.txt", "r") as f:
    input = f.read().splitlines()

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

microseconds = 0
for y in range(len(input)):
    for x in range(len(input[0])):
        if input[y][x] == "." or input[y][x] == "#":
            continue
        microseconds += time[input[y][x]] * (1 + y + x * 1000)

print(microseconds)