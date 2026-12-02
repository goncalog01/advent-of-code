with open("input.txt", "r") as f:
    input = f.read()

pattern = "roygbv"
program = {x : input.count(x) for x in pattern}
total = len(input)
steps = 0
current = 0

while total > 0:
    waypoint = pattern[current]
    if program[waypoint] > 0:
        steps += program[waypoint] * 6
        total -= program[waypoint]
        program[waypoint] = 0
    else:
        diff = 0
        while True:
            current = (current - 1) % len(pattern)
            diff += 1
            waypoint = pattern[current]

            if program[waypoint] > 0:
                steps += len(pattern) - diff
                program[waypoint] -= 1
                total -= 1
                break

print(steps)