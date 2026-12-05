with open("input.txt", "r") as f:
    input = f.read().split()

def press_button(display, button):
    if "*" in button:
        return display * int(button[1:])
    elif "/" in button:
        return display // int(button[1:])
    elif "->" in button:
        a, b = button.split("->")
        return int(str(display).replace(a, b))
    elif button == "oct":
        return int(format(display, "o"))
    elif button == "bksp":
        return display // 10
    else:
        return display * 10 + int(button)

buttons = [b[1:-1] for b in input]

visited = set()
queue = {(0, 0)}
while len(queue) > 0:
    curr = queue.pop()
    visited.add(curr)
    if curr[1] == 3:
        continue
    for button in buttons:
        res = press_button(curr[0], button)
        if (res, curr[1] + 1) not in visited:
            queue.add((res, curr[1] + 1))

print(sum({item[0] for item in visited}))