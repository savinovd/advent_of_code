file_path = "2026/day_04/input.txt"

barcode = open(file_path).read().replace("\n", "")

res = len(barcode)
for period in range(1, len(barcode) + 1):
    fits = True
    for start in range(period):
        colors = set(barcode[start::period]) - {"?"}
        if len(colors) > 1:
            fits = False
            break
    if fits:
        res = period
        break

print(res)
