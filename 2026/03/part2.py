with open("input.txt", "r") as f:
    input = f.read().splitlines()

trees = 0
for gap in range(1, min(len(input), len(input[0]))):
    for y in range(0, len(input)):
            for x in range(0, len(input[0])):
                if input[y][x] != "#":
                    continue
                for i in range(gap):
                    dx, dy = gap - i, i
                    for dx, dy in [(dx, dy), (-dy, dx), (dx - dy, dx + dy)]:
                        nx, ny = x + dx, y + dy

                        if not (0 <= nx < len(input[0]) and 0 <= ny < len(input)) or input[ny][nx] != "#":
                            break
                    else:
                        trees += 1

print(trees)