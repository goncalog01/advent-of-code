with open("input.txt", "r") as f:
    input = f.read().splitlines()

seed = input[0].split(": ")[1]
start = int(input[1].split(": ")[1])
length = int(input[2].split(": ")[1])

step = 1
while len(seed) < start + length - 1:
    seed += seed[step - 1:2 * step - 1][::-1]
    step += 1

print(seed[start - 1:start + length - 1])