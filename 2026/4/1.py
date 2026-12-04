
i = 0
barcodes = []
with open("barcode.txt") as barcode:
    for lines in barcode:
        input = lines.strip()
        barcodes.insert(i, input)
        i += 1
    i = 0

while i < len(barcodes):
    print(barcodes[i])
    i += 1
