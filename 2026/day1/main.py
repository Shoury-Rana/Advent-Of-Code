def getInput():
    with open("input.txt", 'r') as f:
        return f.read().split("\n")

def getFreq():
    ids = getInput()
    ids = [int(id) for id in ids]
    hmap = {}
    for id in ids:
        hmap[id] = hmap.get(id, 0) + 1

    return sorted(hmap, key=lambda k: hmap[k], reverse=True)

def solve1():
    freq = getFreq()
    return freq[0]*freq[1]*freq[2]

def solve2():
    freq = getFreq()
    return freq[-1]*freq[-2]*freq[-3]

print(solve1())
print(solve2())