import math

with open("input.txt", "r") as f:
    input = f.read().splitlines()

seed = input[0].split(": ")[1]
start = int(input[1].split(": ")[1]) + 100000000000000
length = int(input[2].split(": ")[1])

password = ""
for idx in range(start - 1, start + length - 1):
    i = idx
    while i >= len(seed):
        n = (1 + math.isqrt((8 * (i - len(seed)) + 1))) // 2
        k = i - len(seed) - n * (n - 1) // 2
        i = 2 * n - 2 - k
    password += seed[i]

print(password)