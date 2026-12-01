import os
from math import fabs, sqrt

with open(f'{os.path.dirname(__file__)}/input.txt') as f:
    data = f.readlines()
    data = [line.strip('\n') for line in data]

coords = []
for line in data:
    x_str, y_str = line.split(',')
    coords.append((int(x_str), int(y_str)))

area = {}

for i in range(0, len(coords)):
    for j in range(i, len(coords)):
        x1, y1 = coords[i]
        x2, y2 = coords[j]

        width  = fabs(x1 - x2) + 1
        height = fabs(y1 - y2) + 1

        a = width * height

        area[(i, j)] = a

area = dict(sorted(area.items(), key=lambda x: x[1]))

final = list(area.items())[-1]

i, j = final[0][0], final[0][1]

x = coords[i]
y = coords[j]

a = fabs(x[0] - y[0]) + 1
b = fabs(x[1] - y[1]) + 1

print(int(a * b))


# Part 2
points = []
for line in data:
    if not line: continue
    parts = line.split(',')
    # int() handles trailing \r or whitespace automatically
    points.append((int(parts[0]), int(parts[1])))

n = len(points)

# 2. Build Edge Lists
# We store edges to check against later.
# v_edges: (x, y_min, y_max)
# h_edges: (y, x_min, x_max)
v_edges = []
h_edges = []

for i in range(n):
    p1 = points[i]
    p2 = points[(i + 1) % n]
    
    if p1[0] == p2[0]: # Vertical
        v_edges.append((p1[0], min(p1[1], p2[1]), max(p1[1], p2[1])))
    else: # Horizontal
        h_edges.append((p1[1], min(p1[0], p2[0]), max(p1[0], p2[0])))

max_area = 0

# 3. Iterate all pairs of Red Tiles
for i in range(n):
    for j in range(i + 1, n):
        p1 = points[i]
        p2 = points[j]
        
        # Grid Coordinates are inclusive (Tiles)
        # 2 to 9 = 8 tiles. Formula: abs(x1-x2) + 1
        width = abs(p1[0] - p2[0]) + 1
        height = abs(p1[1] - p2[1]) + 1
        area = width * height
        
        if area <= max_area:
            continue
            
        # Rectangle Boundaries
        rx_min, rx_max = min(p1[0], p2[0]), max(p1[0], p2[0])
        ry_min, ry_max = min(p1[1], p2[1]), max(p1[1], p2[1])

        valid_rect = True

        # --- CHECK 1: Do Polygon Edges slice through the rectangle? ---
        # If an edge passes strictly through the interior, the rect contains empty space.
        
        # Check Vertical Edges
        for vx, vy_min, vy_max in v_edges:
            # Strictly inside X range
            if rx_min < vx < rx_max:
                # Strictly overlapping Y range
                if max(ry_min, vy_min) < min(ry_max, vy_max):
                    valid_rect = False
                    break
        if not valid_rect: continue

        # Check Horizontal Edges
        for hy, hx_min, hx_max in h_edges:
            # Strictly inside Y range
            if ry_min < hy < ry_max:
                # Strictly overlapping X range
                if max(rx_min, hx_min) < min(rx_max, hx_max):
                    valid_rect = False
                    break
        if not valid_rect: continue

        # --- CHECK 2: Are the two implied corners valid? ---
        # Corners p1 and p2 are definitely valid (they are Red Tiles).
        # We must check the other two corners: (p1.x, p2.y) and (p2.x, p1.y)
        
        check_corners = [(p1[0], p2[1]), (p2[0], p1[1])]
        
        for cx, cy in check_corners:
            # A. Is it on the boundary?
            on_boundary = False
            for vx, vy_min, vy_max in v_edges:
                if cx == vx and vy_min <= cy <= vy_max:
                    on_boundary = True; break
            if not on_boundary:
                for hy, hx_min, hx_max in h_edges:
                    if cy == hy and hx_min <= cx <= hx_max:
                        on_boundary = True; break
            
            if on_boundary:
                continue

            # B. If not on boundary, is it Inside? (Ray Casting)
            # Ray: y = cy, x > cx
            crossings = 0
            for vx, vy_min, vy_max in v_edges:
                if vx > cx:
                    # Standard Ray Cast: include bottom vertex, exclude top
                    if vy_min <= cy < vy_max:
                        crossings += 1
            
            if crossings % 2 == 0: # Even = Outside
                valid_rect = False
                break
        
        if valid_rect:
            max_area = area

print(max_area)