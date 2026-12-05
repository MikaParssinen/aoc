total = 0

with open("buttons.txt") as file:
    buttons = file.read().split()

reached = {0}

for press in range(3):
    new = set()
    for value in reached:
        for button in buttons:
            name = button[1:-1] # Removes the brackets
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

            new.add(result)
    reached |= new

print(sum(reached))
