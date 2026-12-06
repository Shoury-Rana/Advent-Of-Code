def getInput():
    with open("input.txt", 'r') as f:
        return f.read()

def solve1(barcodes = getInput().splitlines()):
    res = 0

    for barcode in barcodes:
        for l in range(1, len(barcode)+1):
            pattern = ['?'] * l
            valid = True

            for i in range(len(barcode)):
                if barcode[i] == '?':
                    continue

                if pattern[i%l] == '?':
                    pattern[i%l] = barcode[i]
                elif pattern[i%l] != barcode[i]:
                    valid = False
                    break

            if valid:
                res += l
                break

    return res

def solve2():
    barcodes = [getInput().replace('\n', '')]
    return solve1(barcodes=barcodes)

print(solve1())
print(solve2())