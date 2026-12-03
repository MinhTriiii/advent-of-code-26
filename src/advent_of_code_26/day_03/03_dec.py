# Advent of Code 2026 - day 3
from pathlib import Path

with open(Path(__file__).parent / "input.txt", encoding="utf-8") as f:
    field = [list(line.rstrip("\r\n")) for line in f]

# Part 1
# result = 0
# for y, row in enumerate(field):
#     for x, _ in enumerate(row):
#         if field[x][y] == ".":
#             continue
#         adjusted_range = min(140 - x, 140 - y)
#         for i in range(adjusted_range):
#             if field[x + i + 1][y] == "#" and field[x][y + i + 1] == "#" and field[x + i + 1][y + i + 1] == "#":
#                 result += 1
# print(result)

# Part 2
result = 0
for y, row in enumerate(field):
    for x, _ in enumerate(row):
        if field[y][x] == ".":
            continue
        for i in range(141):
            i += 1
            pairs = [(i - j, j) for j in range(i)]
            for pair in pairs:
                try:
                    if field[y + pair[1]][x + pair[0]] == "#" and y + pair[1] >= 0 and x + pair[0] >= 0:
                        if (
                            field[y + pair[1] + pair[0]][x + pair[0] - pair[1]] == "#"
                            and y + pair[1] + pair[0] >= 0
                            and x + pair[0] - pair[1] >= 0
                        ):
                            if field[y + pair[0]][x - pair[1]] == "#" and y + pair[0] >= 0 and x - pair[1] >= 0:
                                result += 1
                except IndexError:
                    continue
print(result)
