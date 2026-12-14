with open("input.txt") as file:
    input = file.read().split("\n\n\n")

def navigate(mazes):
    next_depth = dict()
    for name in mazes:
        next_depth[name] = dict()
        for d in doors:
            maze = [[{} for _ in range(w)] for _ in range(h)]
            x, y = doors[d]
            maze[x][y][d] = 0
            to_do = {(*doors[d], d)}
            while to_do:
                cur = to_do
                to_do = set()
                for x, y, d1 in cur:
                    paths = depth[mazes[name][x][y]]
                    for d2 in paths[d1]:
                        fd = flip[d2]
                        dx, dy = dirs[d2]
                        x2, y2 = x + dx, y + dy
                        if not (0 <= x2 < h and 0 <= y2 < w and fd in depth[mazes[name][x2][y2]]):
                            continue
                        path_len = maze[x][y][d1] + paths[d1][d2]
                        if fd not in maze[x2][y2] or maze[x2][y2][fd] > path_len:
                            maze[x2][y2][fd] = path_len
                            to_do.add((x2, y2, fd))
            out = dict()
            for d1 in doors:
                if d1 == d:
                    continue
                x, y = doors[d1]
                door_dirs = depth[mazes[name][x][y]]
                if d1 in door_dirs:
                    for d2 in door_dirs[d1]:
                        if d2 in maze[x][y]:
                            path_len = maze[x][y][d2] + door_dirs[d1][d2]
                            if d1 not in out or out[d1] > path_len:
                                out[d1] = path_len
            if out:
                next_depth[name][d] = out
    return next_depth

recursive = {}
mundane = {}

for r in input:
    n, r, m = r.split("\n\n")
    n = n[6]
    recursive[n] = r.splitlines()
    mundane[n] = m.splitlines()

h = len(mundane["T"])
w = len(mundane["T"][0])

doors = {
    "N":(0, w // 2),
    "E":(h // 2, w - 1),
    "S":(h - 1, w // 2),
    "W":(h // 2, 0)
}

dirs = {
    "N":(-1, 0),
    "E":(0, 1),
    "S":(1, 0),
    "W":(0, -1)
}

flip = {
    "N":"S",
    "E":"W",
    "S":"N",
    "W":"E"
}

depth = {
    "." : {
        d1 : {
            d2 : 1
            for d2 in dirs if d2 != d1
        }
        for d1 in dirs
        },
    "#" : dict()
}

depth = navigate(mundane)
for _ in range(8):
    depth = navigate(recursive)
depth = navigate({"T" : recursive["T"]})

print(depth["T"]["W"]["E"] - 1)