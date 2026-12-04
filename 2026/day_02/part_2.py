from collections import Counter

file_path = "2026/day_02/input.txt"
colors = "roygbv"
color_counts = Counter(map(colors.index, open(file_path).read().strip()))
position, steps = 0, color_counts[0] * 6
for target in range(5, 0, -1):
    if count := color_counts[target]:
        steps += (target - position) % 6 + (count - 1) * 6
        position = target
print(steps)
