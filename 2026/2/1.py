current = 0
total = 0
order = "roygbv"

with open("program.txt") as file:
    program = file.read()

for char in program:
    target = order.index(char)
    distance = (target - current) % 6
    if distance == 0:
        distance = 6
    total += distance
    current = target

print(total)

