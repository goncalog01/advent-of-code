with open("input.txt", "r") as f:
    input = f.read()

pattern = "roygbv"
current = 0
steps = 0

for waypoint in input:
    while True:
        current = (current + 1) % len(pattern)
        steps += 1
        if pattern[current] == waypoint:
            break

print(steps)