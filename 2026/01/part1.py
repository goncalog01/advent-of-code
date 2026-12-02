import math

with open("input.txt", "r") as f:
    input = f.read().splitlines()

ids = dict()

for id in input:
    if id in ids:
        ids[id] += 1
    else:
        ids[id] = 1

print(math.prod(int(k) for k, _ in sorted(ids.items(), key=lambda x: x[1], reverse=True)[:3]))