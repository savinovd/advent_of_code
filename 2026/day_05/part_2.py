import re

file_path = "2026/day_05/input.txt"

buttons = re.findall(r"\[(.*?)\]", open(file_path).read())

reachable = {0}
current = {0}
while current:
    next_values = set()
    for value in current:
        for button in buttons:
            if button == "oct":
                new_value = int(oct(value)[2:])
            elif button == "bksp":
                new_value = int(str(value)[:-1] or "0")
            elif button.startswith("*"):
                new_value = value * int(button[1:])
            elif button.startswith("/"):
                new_value = value // int(button[1:])
            elif "->" in button:
                old, new = button.split("->")
                new_value = int(str(value).replace(old, new))
            else:
                new_value = int(str(value) + button)
            if new_value <= 9999 and new_value not in reachable:
                next_values.add(new_value)
    reachable |= next_values
    current = next_values

res = sum(reachable)

print(res)
