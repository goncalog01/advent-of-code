with open("input.txt", "r") as f:
    input = f.read().splitlines()

def merge(ranges):
    merged = list()
    for a, b in sorted(ranges):
        if merged and a <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    return merged

ranges = [(2026, 2026)]
for line in input[::-1]:
    parts = line.split()

    if "+" in parts:
        op = parts[3]
        op_n = int(parts[4])
    elif "-" in parts:
        op = parts[3]
        op_n = int(parts[2])

    if "if" in parts:
        cond = parts[7]
        cond_n = int(parts[8])
    else:
        cond = None

    cond_low, cond_high = -float("inf"), float("inf")
    if cond == "<":
        cond_high = cond_n - 1
    elif cond == ">":
        cond_low = cond_n + 1

    found = list()
    for a, b in ranges:
        pa, pb = (a - op_n, b - op_n) if op == "+" else (op_n - b, op_n - a)
        if max(pa, cond_low) <= min(pb, cond_high):
            found.append((max(pa, cond_low), min(pb, cond_high)))
        if cond == "<" and max(a, cond_n) <= b:
            found.append((max(a, cond_n), b))
        if cond == ">" and a <= min(b, cond_n):
            found.append((a, min(b, cond_n)))

    ranges = merge(found)

print(sum(b - a + 1 for a, b in ranges))