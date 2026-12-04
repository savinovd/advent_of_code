from itertools import combinations

file_path = "2026/day_03/input.txt"

lines = open(file_path).read().splitlines()

trees = set()
for row, line in enumerate(lines):
    for column, cell in enumerate(line):
        if cell == "#":
            trees.add((row, column))

res = 0
for (row_1, column_1), (row_2, column_2) in combinations(sorted(trees), 2):
    row_delta = row_2 - row_1
    column_delta = column_2 - column_1
    corner_3 = (row_1 + column_delta, column_1 - row_delta)
    corner_4 = (row_2 + column_delta, column_2 - row_delta)
    if corner_3 in trees and corner_4 in trees:
        res += 1

print(res // 2)
