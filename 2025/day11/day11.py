import os

# 1. Parse the input
def txt2dict(data):
    grid = {}
    for line in data:
        pair = line.strip().split(': ')
        key = pair[0]
        values = pair[1].split(' ')
        grid[key] = values
    return grid

file_path = os.path.join(os.path.dirname(__file__), 'input.txt')
with open(file_path) as f:
    raw_data = f.readlines()
    graph = txt2dict(raw_data)


#region Part 1

# 2. Define the Solver (DFS with Memoization)
memo = {} # A cache to store results we've already calculated

def count_total_path(current_node, target_node):
    # Base Case 1: We found the exit!
    if current_node == target_node:
        return 1
    
    # Base Case 2: We are at a node with no outgoing connections
    if current_node not in graph:
        return 0
    
    # Base Case 3: We have already calculated the answer for this node
    if current_node in memo:
        return memo[current_node]

    # Recursive Step: Sum the paths of all neighbors
    total_paths = 0
    for neighbor in graph[current_node]:
        total_paths += count_total_path(neighbor, target_node)
    
    # Store the result in cache before returning
    memo[current_node] = total_paths
    return total_paths

# 3. Run the solution
total = count_total_path('you', 'out')

print(f"Total paths from 'you' to 'out': {total}")


#region Part 2

# 2. Generalized Counter
# We use a closure (a function inside a function) so we can 
# create a fresh 'memo' cache for every new start/end pair we calculate.
def count_paths(start_node, end_node):
    memo = {} 

    def _search(current):
        # Hit the target? That's 1 valid path.
        if current == end_node:
            return 1
        # Dead end? That's 0 paths.
        if current not in graph:
            return 0
        # Already calculated? Return cached value.
        if current in memo:
            return memo[current]

        # recursive step
        total = 0
        for neighbor in graph[current]:
            total += _search(neighbor)
        
        memo[current] = total
        return total

    return _search(start_node)

# 3. Calculate the two possible orders

# Order A: svr -> dac -> fft -> out
# We multiply the possibilities of each leg.
leg_1a = count_paths('svr', 'dac')
leg_2a = count_paths('dac', 'fft')
leg_3a = count_paths('fft', 'out')
total_order_a = leg_1a * leg_2a * leg_3a

# Order B: svr -> fft -> dac -> out
leg_1b = count_paths('svr', 'fft')
leg_2b = count_paths('fft', 'dac')
leg_3b = count_paths('dac', 'out')
total_order_b = leg_1b * leg_2b * leg_3b

# 4. Final Result
grand_total = total_order_a + total_order_b

print("--- Analysis ---")
print(f"Paths taking order (dac -> fft): {total_order_a}")
print(f"Paths taking order (fft -> dac): {total_order_b}")
print(f"Total valid paths: {grand_total}")