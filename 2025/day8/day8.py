import math
import os

# --------- DSU ----------
def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def union(parent, size, a, b):
    ra, rb = find(parent, a), find(parent, b)
    if ra != rb:
        parent[rb] = ra
        size[ra] += size[rb]
        return True
    return False


# --------- FILE INPUT ----------
with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    points = [tuple(map(int, line.split(','))) for line in f if line.strip()]

n = len(points)

# --------- PRECOMPUTE ALL PAIRS ----------
pairs = []
for i in range(n):
    for j in range(i + 1, n):
        d = math.dist(points[i], points[j])
        pairs.append((d, i, j))

pairs.sort()


# ========================================
#                PART 1
# ========================================
parent1 = list(range(n))
size1 = [1] * n

# connect 1000 closest
for _, a, b in pairs[:1000]:
    union(parent1, size1, a, b)

# compute component sizes
comp = {}
for i in range(n):
    r = find(parent1, i)
    comp[r] = comp.get(r, 0) + 1

largest = sorted(comp.values(), reverse=True)[:3]
part1_result = largest[0] * largest[1] * largest[2]

print("Part 1 result:", part1_result)


# ========================================
#                PART 2
# ========================================
parent2 = list(range(n))
size2 = [1] * n
components = n
last_pair = None

# keep connecting until fully connected
for _, a, b in pairs:
    if union(parent2, size2, a, b):
        components -= 1
        last_pair = (a, b)

    if components == 1:
        break

# multiply X coordinates of the last connecting pair
x1 = points[last_pair[0]][0]
x2 = points[last_pair[1]][0]
part2_result = x1 * x2

print("Part 2 result:", part2_result)
