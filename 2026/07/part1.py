import numpy as np

with open("input.txt", "r") as f:
    input = f.read().splitlines()

def find_coordinates(locations, target):
    instruction = locations[target]
    if "at" in instruction:
        return instruction[1]
    elif "from" in instruction:
        return tuple(np.add(instruction[1], find_coordinates(locations, instruction[2])))
    else:
        return tuple(np.mean([find_coordinates(locations, instruction[1]), find_coordinates(locations, instruction[2])], axis=0))

locations = dict()
for line in input:
    instruction = line.split()
    if "at" in instruction:
        coords = tuple(map(int, instruction[3].split(",")))
        locations[instruction[0]] = ["at", coords]
    elif "from" in instruction:
        coords = tuple(map(int, instruction[2].split(",")))
        locations[instruction[0]] = ["from", coords, instruction[4]]
    else:
        locations[instruction[0]] = ["between", instruction[3], instruction[5]]

coords = find_coordinates(locations, "SHOVEL")
print(f"{int(coords[0])},{int(coords[1])}")