with open("input.txt", "r") as f:
    input = f.read().splitlines()

trees = 0
for gap in range(1, min(len(input), len(input[0]))):
    for y in range(0, len(input)):
            for x in range(0, len(input[0])):
                if input[y][x] != "#":
                    continue
                for i in range(gap):
                    dx = gap - i
                    dy = i
                    cur_x = x
                    cur_y = y
                    for offset in [(dx, dy), (-dy, dx), (-dx, -dy)]:
                        if 0 <= cur_x + offset[0] < len(input[0]) and 0 <= cur_y + offset[1] < len(input) and input[cur_y + offset[1]][cur_x + offset[0]] == "#":
                            cur_x += offset[0]
                            cur_y += offset[1]
                        else:
                            break
                    else:
                        trees += 1

print(trees)