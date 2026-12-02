# Advent of Code 2026 - day 2
from pathlib import Path

with open(Path(__file__).parent / "input.txt", encoding="utf-8") as f:
    program = "".join(f.read().split())

# Part 1
# pattern = ["r", "o", "y", "g", "b", "v", "r", "o", "y", "g", "b", "v"]
# position = 0
# result = 0
# for color in program:
#     shift = next(index for index, elem in enumerate(pattern[position + 1 : position + 7]) if elem == color) + 1
#     result += shift
#     position = (position + shift) % 6
# print(result)

# Part 2
red = 0
orange = 0
yellow = 0
green = 0
blue = 0
violet = 0
for color in program:
    match color:
        case "r":
            red += 1
        case "o":
            orange += 1
        case "y":
            yellow += 1
        case "g":
            green += 1
        case "b":
            blue += 1
        case "v":
            violet += 1
print(f"red={red}, orange={orange}, yellow={yellow}, green={green}, blue={blue}, violet={violet}")
print(red * 6 + ((violet - 1) * 6 + 5) + ((green - 1) * 6 + 4) + ((yellow - 1) * 6 + 5) + ((orange - 1) * 6 + 5))
