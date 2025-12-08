import os

with open(f'{os.path.dirname(__file__)}/input.txt', 'r') as f:
    data = [list(line.strip()) for line in f]

# Part 1
height = len(data)
width = len(data[0])

beams = set()
for x in range(width):
    if data[0][x] == 'S':
        beams.add(x)
        break
        
total_splits = 0

for y in range(height):
    next_beams = set()
    
    for x in beams:
        if x < 0 or x >= width:
            continue
            
        cell = data[y][x]
        
        if cell == '^':
            total_splits += 1
            next_beams.add(x - 1)
            next_beams.add(x + 1)
        else:
            next_beams.add(x)
    
    beams = next_beams

print(f"Total splits activated: {total_splits}")

# Part 2
beams = {}      # key = x-coordinate, value = number of timelines (count)

for x in range(width):
    if data[0][x] == 'S':
        beams[x] = 1  # start with 1 timeline
        break
        
for y in range(height):
    next_beams = {}
    
    for x, count in beams.items():
        if x < 0 or x >= width:
            continue
        
        cell = data[y][x]
        
        if cell == '^':            
            next_beams[x - 1] = next_beams.get(x - 1, 0) + count
            
            next_beams[x + 1] = next_beams.get(x + 1, 0) + count
            
        else:
            next_beams[x] = next_beams.get(x, 0) + count
    
    beams = next_beams

total_timelines = sum(beams.values())
print(f"Total active timelines: {total_timelines}")