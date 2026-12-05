# Advent of Code 2026 - day 5

# Part 1
buttons = ["9", "0->2", "1->9", "*7", "bksp", "/2", "*8", "4", "oct"]
# patterns = list(product(buttons, repeat=6))
# # patterns_2 = list(product(buttons, repeat=2))
# # patterns_3 = list(product(buttons, repeat=3))
# # patterns.extend(patterns_2)
# # patterns.extend(patterns_3)
# result_list = []

# for pattern in patterns:
#     start = "0"
#     for button in pattern:
#         match button:
#             case "9":
#                 if start == "0":
#                     start = "9"
#                 else:
#                     start = start + "9"
#             case "0->2":
#                 start = start.replace("0", "2")
#             case "1->9":
#                 start = start.replace("1", "9")
#             case "*7":
#                 start = str(int(start) * 7)
#             case "bksp":
#                 start = start[:-1]
#                 if start == "":
#                     start = "0"
#             case "/2":
#                 start = str(int(start) // 2)
#             case "*8":
#                 start = str(int(start) * 8)
#             case "4":
#                 if start == "0":
#                     start = "4"
#                 else:
#                     start = start + "4"
#             case "oct":
#                 start = str(oct(int(start))[2:])
#     if start not in result_list and len(start) < 5:
#         result_list.append(start)

# result_list = [int(result) for result in result_list]
# result_list.sort()
# temp = [i for i in range(10000)]
# missing = set(temp).difference(result_list)
# print(missing)


# Part 2 (Tip from Claude)
def press(input_value, button):
    match button:
        case "9":
            if input_value == "0":
                value = "9"
            else:
                value = input_value + "9"
        case "0->2":
            value = input_value.replace("0", "2")
        case "1->9":
            value = input_value.replace("1", "9")
        case "*7":
            value = str(int(input_value) * 7)
        case "bksp":
            value = input_value[:-1]
            if value == "":
                value = "0"
        case "/2":
            value = str(int(input_value) // 2)
        case "*8":
            value = str(int(input_value) * 8)
        case "4":
            if input_value == "0":
                value = "4"
            else:
                value = input_value + "4"
        case "oct":
            value = str(oct(int(input_value))[2:])
    if len(value) > 4:
        return input_value
    else:
        return value


result_set = set()
explore_list = ["0"]
while explore_list:
    number = explore_list.pop()
    for button in buttons:
        if press(input_value=number, button=button) not in result_set:
            result_set.add(press(input_value=number, button=button))
            explore_list.append(press(input_value=number, button=button))

result_list = [int(result) for result in result_set]
print(sum(result_list))
