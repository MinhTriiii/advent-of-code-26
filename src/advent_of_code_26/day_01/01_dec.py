# Advent of Code 2026 - day 1
from collections import Counter
from heapq import nsmallest
from pathlib import Path

with open(Path(__file__).parent / "input.txt", encoding="utf-8") as f:
    numbers = [int(value) for value in f.read().split()]

# Part 1
counts = Counter(numbers)
most_common = counts.most_common(3)
# result = 1

# for value, _ in most_common:
#     result *= value
# print(result)

# Part 2
least_common = nsmallest(3, counts.items(), key=lambda item: item[1])
print(least_common)
result = 1

for value, _ in least_common:
    result *= value
print(result)
