from itertools import combinations

file_path = "2026/day_03/input.txt"

lines = open(file_path).read().splitlines()

trees = set()
for row, line in enumerate(lines):
    for column, cell in enumerate(line):
        if cell == "#":
            trees.add((row, column))

res = 0
for (top, left), (top_2, right) in combinations(sorted(trees), 2):
    if top != top_2:
        continue
    bottom = top + right - left
    if (bottom, left) in trees and (bottom, right) in trees:
        res += 1

print(res)
