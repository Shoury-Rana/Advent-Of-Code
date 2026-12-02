def getInput():
    with open("input.txt", 'r') as f:
        return f.read()

def solve1(prog=None):
    if prog is None:
        prog = getInput()
    waypoints = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

    curr = 0
    res = 0
    for color in prog:
        target = waypoints[color]
        waypointsLen = len(waypoints)

        res += (target-curr-1)%waypointsLen+1
        curr = target

    return res

def solve2():
    prog = getInput()
    hmap = {}
    priority = ["r", "v", "b", "g", "y", "o"]
    output = ""

    for color in prog:
        hmap[color] = hmap.get(color, 0)+1

    for k in priority:
        output += k * hmap.get(k, 0)

    return solve1(output)

print(solve1())
print(solve2())