import os

with open(f'{os.path.dirname(__file__)}/input.txt') as f:
    data = [d.strip('\n') for d in f.readlines()]

    nums = []
    grid = []

    # parse shapes (0..29 in your original approach: each block is 5 lines: idx, 3 lines, blank)
    for i in range(0, 30, 5):
        nums.append([int(data[i].strip(':')), data[i+1:i+4]])

    # parse regions
    for i in range(30, len(data)):
        a = data[i].split()
        b = a[0].split(':')[0].split('x')
        grid.append([[int(b[0]), int(b[1])], [int(n) for n in a[1:]]])

# compute area of each shape (number of '#')
shape_areas = []
for idx, shape in nums:
    area = sum(row.count('#') for row in shape)
    shape_areas.append(area)

count_fit = 0
fitting_regions = []

for r_idx, (region, need) in enumerate(grid):
    w, h = region
    region_area = w * h

    required_area = 0
    for i, c in enumerate(need):
        required_area += c * shape_areas[i]

    # FIX: allow presents to occupy <= region area (they don't have to fill it exactly)
    if required_area <= region_area:
        count_fit += 1
        fitting_regions.append((r_idx, region, required_area, region_area))

print("Answer:", count_fit)
