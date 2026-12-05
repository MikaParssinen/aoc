total = 0

with open("map.txt") as file:
    grid = file.read().split()

trees = set()
for row, line in enumerate(grid):
    for col, char in enumerate(line):
        if char == "#":
            trees.add((row, col))

for row, col in trees:
    for size in range(1, len(grid)):
        if (row, col + size) in trees and (row + size, col) in trees and (row + size, col + size) in trees:
            total += 1

print(total)