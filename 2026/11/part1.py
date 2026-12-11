with open("input.txt", "r") as f:
    input = f.read().splitlines()

acc = 2026
for line in input:
    parts = line.split()
    if ("if" in parts and parts[-2] == "<" and acc >= int(parts[-1])
        or "if" in parts and parts[-2] == ">" and acc <= int(parts[-1])
    ):
        continue

    if parts[3] == "+":
        acc += int(parts[4])
    elif parts[3] == "-":
        acc = int(parts[2]) - acc

print(acc)