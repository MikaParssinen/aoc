order = "roygbv"

with open("program.txt") as file:
    program = file.read()

counts = [0] * 6  # [0, 0, 0, 0, 0, 0]
for char in program:
    counts[order.index(char)] += 1

current = 0
total = 0

for _ in range(len(program)):
    # Follow the elfes order: get the instruction that would cause it to move the furthest
    for d in range(6, 0, -1):
        target = (current + d) % 6
        if counts[target] > 0:
            counts[target] -= 1
            total += d
            current = target
            break

print(total)