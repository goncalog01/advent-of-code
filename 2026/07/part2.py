import z3

with open("input.txt", "r") as f:
    input = f.read().splitlines()

def get_var(name):
    if name not in locations:
        locations[name] = (z3.Real(f'{name}_x'), z3.Real(f'{name}_y'))

    return locations[name]

locations = dict()
solver = z3.Solver()

for line in input:
    instruction = line.split()
    if "at" in instruction:
        node = get_var(instruction[0])
        coords = tuple(map(int, instruction[3].split(",")))
        solver.add(node[0] == coords[0])
        solver.add(node[1] == coords[1])
    elif "from" in instruction:
        node = get_var(instruction[0])
        start = get_var(instruction[4])
        coords = tuple(map(int, instruction[2].split(",")))
        solver.add(node[0] == (start[0] + coords[0]))
        solver.add(node[1] == (start[1] + coords[1]))
    else:
        node = get_var(instruction[0])
        neighbor1 = get_var(instruction[3])
        neighbor2 = get_var(instruction[5])
        solver.add(node[0] == ((neighbor1[0] + neighbor2[0])/2))
        solver.add(node[1] == ((neighbor1[1] + neighbor2[1])/2))

solver.check()
model = solver.model()
x, y = get_var("X")
print(f"{model.evaluate(x)},{model.evaluate(y)}")