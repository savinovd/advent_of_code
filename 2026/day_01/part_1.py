from collections import Counter
from math import prod

file_path = "2026/day_01/input.txt"

frequency = Counter([int(token) for token in open(file_path).read().split()])
print(prod(sorted(frequency, key=frequency.get)[-3:]))
