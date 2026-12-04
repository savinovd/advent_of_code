file_path = "2026/day_04/input.txt"

barcodes = open(file_path).read().splitlines()

res = 0
for barcode in barcodes:
    for period in range(1, len(barcode) + 1):
        fits = True
        for start in range(period):
            colors = set(barcode[start::period]) - {"?"}
            if len(colors) > 1:
                fits = False
                break
        if fits:
            res += period
            break

print(res)
