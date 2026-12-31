from fractions import Fraction
import re

def getInput():
    with open("input.txt", 'r') as f:
        return f.read().splitlines()

def parse_instructions():
    rule1 = {}
    rule2 = []
    rule3 = []
    at_re = re.compile(r"^([A-Z]+) is at (-?\d+),(-?\d+)$")
    offset_re = re.compile(r'^([A-Z]+) is "?([+-]?\d+),([+-]?\d+)"? from ([A-Z]+)$')
    between_re = re.compile(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$")

    text = getInput()
    for line in text:
        line = line.strip()
        if not line:
            continue
        
        if m := at_re.match(line):
            name, x, y = m.groups()
            rule1[name] = (int(x), int(y))
        elif m := offset_re.match(line):
            name, dx, dy, src = m.groups()
            rule2.append((name, int(dx), int(dy), src))
        elif m := between_re.match(line):
            name, a, b = m.groups()
            rule3.append((name, a, b))
        else:
            print(f"Unmatched line: {line}")

    return (rule1, rule2, rule3)


def solve1():
    rev_grid = {}
    rule1, rule2, rule3 = parse_instructions()

    while True:
        prev = len(rev_grid)

        for ele, rule in rule1.items():
            rev_grid[ele] = rule

        for ele, dx, dy, src in rule2:
            if src not in rev_grid:
                continue
            x, y = rev_grid[src]
            rev_grid[ele] = (dx + x, dy + y)

        for ele, p1, p2 in rule3:
            if p1 not in rev_grid or p2 not in rev_grid:
                continue
            p1x, p1y = rev_grid[p1]
            p2x, p2y = rev_grid[p2]
            mx, my = (p1x + p2x) / 2, (p1y + p2y) / 2
            rev_grid[ele] = (mx, my)

        if len(rev_grid) == prev:
            break

    print(rev_grid["SHOVEL"])

def solve2():
    rule1, rule2, rule3 = parse_instructions()
    rev_grid = {}

    while True:
        prev = len(rev_grid)

        for ele, coords in rule1.items():
            rev_grid.setdefault(ele, coords)

        for ele, dx, dy, src in rule2:
            if src in rev_grid and ele not in rev_grid:
                x, y = rev_grid[src]
                rev_grid[ele] = (x + dx, y + dy)
            elif ele in rev_grid and src not in rev_grid:
                x, y = rev_grid[ele]
                rev_grid[src] = (x - dx, y - dy)

        for ele, a, b in rule3:
            if a in rev_grid and b in rev_grid and ele not in rev_grid:
                ax, ay = rev_grid[a]
                bx, by = rev_grid[b]
                rev_grid[ele] = ((ax + bx) / 2, (ay + by) / 2)
            elif ele in rev_grid:
                mx, my = rev_grid[ele]
                if a in rev_grid and b not in rev_grid:
                    ax, ay = rev_grid[a]
                    rev_grid[b] = (2 * mx - ax, 2 * my - ay)
                elif b in rev_grid and a not in rev_grid:
                    bx, by = rev_grid[b]
                    rev_grid[a] = (2 * mx - bx, 2 * my - by)

        if len(rev_grid) == prev:
            break

    if "X" not in rev_grid:
        eqs = []

        for ele, dx, dy, src in rule2:
            if ele not in rev_grid or src not in rev_grid:
                eqs.append(({ele: 1, src: -1}, dx, dy))

        for ele, a, b in rule3:
            if ele not in rev_grid or a not in rev_grid or b not in rev_grid:
                eqs.append(({ele: 2, a: -1, b: -1}, 0, 0))

        unknowns = sorted({k for coeffs, _, _ in eqs for k in coeffs if k not in rev_grid})
        idx = {u: i for i, u in enumerate(unknowns)}
        n = len(unknowns)

        def solve_axis(axis):
            mat = []
            for coeffs, dx, dy in eqs:
                row = [Fraction(0)] * (n + 1)
                rhs = Fraction(dx if axis == 0 else dy)
                for k, c in coeffs.items():
                    if k in rev_grid:
                        rhs -= Fraction(c) * Fraction(rev_grid[k][axis])
                    else:
                        row[idx[k]] += Fraction(c)
                row[n] = rhs
                mat.append(row)

            r = 0
            pivots = {}
            for c in range(n):
                p = next((i for i in range(r, len(mat)) if mat[i][c] != 0), None)
                if p is None:
                    continue
                mat[r], mat[p] = mat[p], mat[r]
                mat[r] = [v / mat[r][c] for v in mat[r]]
                for i in range(len(mat)):
                    if i != r and mat[i][c] != 0:
                        f = mat[i][c]
                        mat[i] = [mat[i][j] - f * mat[r][j] for j in range(n + 1)]
                pivots[c] = r
                r += 1
            return {u: int(mat[pivots[c]][n]) for u, c in idx.items() if c in pivots}

        sx, sy = solve_axis(0), solve_axis(1)
        for u in sx:
            if u in sy:
                rev_grid[u] = (sx[u], sy[u])

    print(rev_grid["X"])


solve1()
solve2()
