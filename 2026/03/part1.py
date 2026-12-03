with open("input.txt", "r") as f:
    input = f.read().splitlines()

trees = 0
for gap in range(1, min(len(input), len(input[0]))):
    for y in range(0, len(input) - gap):
        for x in range(0, len(input[0]) - gap):
            if input[y][x] == "#" and input[y + gap][x] == "#" and input[y][x + gap] == "#" and input[y + gap][x + gap] == "#":
                trees += 1

print(trees)