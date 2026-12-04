with open("input.txt", "r") as f:
    input = f.read().splitlines()

def valid(sequence):
    colors = list()
    for color in sequence:
        if color not in colors and color != "?":
            colors.append(color)
    return len(colors) < 2

total = 0
for barcode in input:
    for inst_len in range(1, len(barcode) + 1):
        found = False
        for i in range(0, inst_len):
            colors = ""
            for j in range(i, len(barcode), inst_len):
                colors += barcode[j]
            if not valid(colors):
                break
        else:
            total += inst_len
            found = True
        if found:
            break

print(total)