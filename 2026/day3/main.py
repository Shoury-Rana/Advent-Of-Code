def getInput():
    with open("input.txt", 'r') as f:
        return f.read()

def solve1(area=getInput().splitlines()):
    areaLen = len(area)
    res = 0

    for i in range(areaLen-1):
        for j in range(areaLen-1):
            for k in range(1, min(areaLen-i, areaLen-j)):
                if area[i][j] == area[i+k][j] == area[i][j+k] == area[i+k][j+k] == '#':
                    res += 1

    return res

def solve2():
    area = [list(r) for r in getInput().splitlines()]
    areaLen = len(area)
    res = 0
    for i in range(len(area)):
        for j in range(len(area)):
            if area[i][j] != '#':
                continue
            for r1 in range(1, areaLen - i):
                for r2 in range(0, areaLen - i - r1):
                    if j - r2 >= 0 and j + r1 < areaLen:
                        if area[i][j] == area[i + r2][j + r1] == area[i + r1][j - r2] == area[i + r1 + r2][j + r1 - r2] == '#':
                            res += 1

    return res
    
print(solve1())
print(solve2())
