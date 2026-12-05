total = 0

with open("map.txt") as file:
    grid = file.read().split()

trees = set()
for row, line in enumerate(grid):
    for col, char in enumerate(line):
        if char == "#":
            trees.add((row, col))

for r1, c1 in trees:
    for r2, c2 in trees:
        if (r1, c1) == (r2, c2):
            continue
        dr = r2 - r1
        dc = c2 - c1
        if (r1 - dc, c1 + dr) in trees and (r2 - dc, c2 + dr) in trees:
            total += 1

print(total // 4)