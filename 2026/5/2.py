with open("buttons.txt") as file:
    buttons = file.read().split()

reached = {0}
changed = True

while changed:
    changed = False
    new = set()
    for value in reached:
        for button in buttons:
            name = button[1:-1]
            text = str(value)

            if name == "oct":
                result = int(oct(value)[2:])
            elif name == "bksp":
                result = int(text[:-1]) if len(text) > 1 else 0
            elif name.startswith("*"):
                result = value * int(name[1:])
            elif name.startswith("/"):
                result = value // int(name[1:])
            elif "->" in name:
                a, b = name.split("->")
                result = int(text.replace(a, b))
            else:
                if value == 0:
                    result = int(name)
                else:
                    result = int(text + name)

            if result > 9999:
                continue
            if result not in reached:
                new.add(result)

    if new:
        reached |= new
        changed = True

print(sum(reached))
