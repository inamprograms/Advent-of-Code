def repair_barcode(barcode):
    for length in range(1, len(barcode) + 1):
        found = True
        candidate = list(barcode[:length])

        for i in range(len(barcode)):
            j = i % length

            if barcode[i] == '?':
                continue

            if candidate[j] == '?':
                candidate[j] = barcode[i]

            elif candidate[j] != barcode[i]:
                found = False
                break

        if found:
            return length

    return len(barcode)
    
with open("./input.txt", 'r') as f:
    barcodes = f.read().splitlines()
    
total = 0
for barcode in barcodes:
    cost = repair_barcode(barcode)
    total += cost
    
print(total)