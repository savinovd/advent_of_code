file_path = "2026/day_02/input.txt"
colors = "roygbv"
position = steps = 0
for target in map(colors.index, open(file_path).read().strip()):
    steps += (target - position) % 6 or 6
    position = target
print(steps)
