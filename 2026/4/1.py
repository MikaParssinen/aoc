
i = 0
barcodes = []
with open("barcode.txt") as barcode:
    for line in barcode:
        barcodes.append(line.strip())

while i < len(barcodes):
    print(barcodes[i])
    i += 1
