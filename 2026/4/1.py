
total = 0
with open("barcode.txt") as file:
    barcodes = file.read().split()

for barcode in barcodes:
    for length in range(1, len(barcode) + 1):
        slots = [None] * length
        ok = True
        for i, char in enumerate(barcode):
            if char == "?":
                continue
            slot = i % length
            if slots[slot] is None:
                slots[slot] = char
            elif slots[slot] != char:
                ok = False
                break

        if ok:
            total += length
            break

print(total)
