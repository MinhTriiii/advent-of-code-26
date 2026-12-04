# Advent of Code 2026 - day 4
from pathlib import Path


def check_pattern(generated_sequence: list, given_sequence: list) -> bool:
    return all(
        expected == "?" or actual == expected
        for actual, expected in zip(generated_sequence, given_sequence, strict=False)
    )


barcodes = Path("input.txt").read_text().replace("\n", "").strip()

colors = ["r", "o", "y", "g", "b", "v"]
result = 0
# Part 1
# for barcode in barcodes:
#     for idx, bar in enumerate(barcode):
#         idx += 1
#         found = False
#         if bar == "?":
#             patterns = list(product(colors, repeat=idx))
#             for pattern in patterns:
#                 generated_barcode = list(pattern) * (ceil(len(barcode) / idx))
#                 if check_pattern(generated_sequence=generated_barcode[: len(barcode)], given_sequence=barcode):
#                     result += idx
#                     found = True
#                     break
#         else:
#             patterns = list(product(colors, repeat=idx - 1))
#             for pattern in patterns:
#                 generated_barcode = (list(pattern) + [bar]) * (ceil(len(barcode) / idx))
#                 if check_pattern(generated_sequence=generated_barcode[: len(barcode)], given_sequence=barcode):
#                     result += idx
#                     found = True
#                     break
#         if found:
#             break
# print(result)


# Part 2 - Claude
def min_period(s: str) -> int:
    n = len(s)
    for p in range(1, n + 1):
        slots = [None] * p
        ok = True
        for i, c in enumerate(s):
            if c == "?":
                continue
            r = i % p
            if slots[r] is None:
                slots[r] = c
            elif slots[r] != c:
                ok = False
                break
        if ok:
            return p
    return n


print(min_period(barcodes))
