import os
import re
import itertools

# Set up file path
file_path = os.path.join(os.path.dirname(__file__), 'input.txt')

total_min_presses = 0

with open(file_path, 'r') as file:
    for line in file:
        line = line.strip()
        if not line:
            continue

        # 1. Parse the Target Diagram [...]
        target_str = re.search(r'\[(.*?)\]', line).group(1)
        # Convert to list of integers: '.' -> 0 (off), '#' -> 1 (on)
        target_lights = [1 if char == '#' else 0 for char in target_str]
        num_lights = len(target_lights)

        # 2. Parse the Buttons (...)
        # re.findall returns a list of strings like "0,1,3" or "2"
        button_matches = re.findall(r'\((.*?)\)', line)
        buttons = []
        for match in button_matches:
            # Convert string "0,1,3" into list of integers [0, 1, 3]
            affected_indices = [int(x) for x in match.split(',')]
            buttons.append(affected_indices)
        
        num_buttons = len(buttons)
        found_for_machine = False

        # 3. Find fewest presses
        # We try combinations of length 0, then length 1, then length 2...
        # The first valid combination we find is guaranteed to be the minimum.
        for r in range(num_buttons + 1):
            # combinations returns tuples of indices, e.g., (0, 2) means press button 0 and button 2
            for combo in itertools.combinations(range(num_buttons), r):
                
                # Start with all lights off
                current_lights = [0] * num_lights
                
                # Press the buttons in this combination
                for btn_index in combo:
                    affected_indices = buttons[btn_index]
                    for light_idx in affected_indices:
                        # XOR toggle: 0 becomes 1, 1 becomes 0
                        current_lights[light_idx] ^= 1
                
                # Check if we matched the target
                if current_lights == target_lights:
                    total_min_presses += r
                    found_for_machine = True
                    break # Stop checking other combinations for this length
            
            if found_for_machine:
                break # Stop checking larger lengths for this machine

print(f"Fewest total button presses required: {total_min_presses}")


#region part 2
def solve_part1(grid):
    R = len(grid)
    C = len(grid[0])
    seen = [[False]*C for _ in range(R)]

    total = 0

    for i in range(R):
        for j in range(C):
            if seen[i][j]:
                continue

            color = grid[i][j]
            stack = [(i, j)]
            seen[i][j] = True
            region = []

            # collect region
            while stack:
                x, y = stack.pop()
                region.append((x, y))
                for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < R and 0 <= ny < C and not seen[nx][ny] and grid[nx][ny] == color:
                        seen[nx][ny] = True
                        stack.append((nx, ny))

            # area
            area = len(region)

            # perimeter-like but with sides count
            sides = 0

            # For each direction, detect "runs" of exposed edges
            for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
                # We project cells along the perpendicular axis
                # Key idea: An edge contributes a side RUN when either:
                #   - boundary exists AND
                #   - the edge above this is not connected
                edges = []
                for x, y in region:
                    nx, ny = x + dx, y + dy
                    if not (0 <= nx < R and 0 <= ny < C and grid[nx][ny] == color):
                        # exposed edge
                        if dx:
                            edges.append((y, x))  # sort by y axis
                        else:
                            edges.append((x, y))  # sort by x axis

                edges.sort()

                # Count runs
                prev_a, prev_b = None, None
                for a, b in edges:
                    if prev_a is None or a != prev_a or b != prev_b + 1:
                        sides += 1
                    prev_a, prev_b = a, b

            total += area * sides

    return total


# part2
import sys
import re
import math

def parse_line(line):
    # Regex to capture groups
    re_buttons = re.compile(r'\(([\d,]+)\)')
    re_targets = re.compile(r'\{([\d,]+)\}')

    # Find button definitions
    buttons = []
    for match in re_buttons.findall(line):
        indices = [int(x) for x in match.split(',')]
        buttons.append(indices)

    # Find target definition
    targets = []
    target_match = re_targets.search(line)
    if target_match:
        targets = [int(x) for x in target_match.group(1).split(',')]

    return buttons, targets

def solve_machine(buttons, targets):
    num_buttons = len(buttons)  # Columns (variables)
    num_targets = len(targets)  # Rows (equations)

    # Build Matrix A (num_targets x num_buttons) and Vector b
    # We create an augmented matrix [A|b]
    # matrix[row][col]
    matrix = [[0.0 for _ in range(num_buttons + 1)] for _ in range(num_targets)]

    # Fill A
    for col_idx, affected_rows in enumerate(buttons):
        for row_idx in affected_rows:
            if row_idx < num_targets:
                matrix[row_idx][col_idx] = 1.0

    # Fill b (last column)
    for i in range(num_targets):
        matrix[i][num_buttons] = float(targets[i])

    # Gaussian Elimination to get Row Echelon Form (REF)
    pivot_row = 0
    pivot_cols = [-1] * num_targets
    
    for col in range(num_buttons):
        if pivot_row >= num_targets:
            break
            
        # Find pivot in current column
        sel = pivot_row
        for i in range(pivot_row, num_targets):
            if abs(matrix[i][col]) > abs(matrix[sel][col]):
                sel = i
        
        if abs(matrix[sel][col]) < 1e-9:
            continue # Column is all zeros

        # Swap rows
        matrix[sel], matrix[pivot_row] = matrix[pivot_row], matrix[sel]

        # Normalize pivot row
        div = matrix[pivot_row][col]
        for j in range(col, num_buttons + 1):
            matrix[pivot_row][j] /= div

        # Eliminate other rows (convert to RREF directly simplifies things)
        # But standard Gaussian usually eliminates rows below. 
        # Let's do full elimination (Gauss-Jordan) to make solving easier
        for i in range(num_targets):
            if i != pivot_row:
                mul = matrix[i][col]
                for j in range(col, num_buttons + 1):
                    matrix[i][j] -= mul * matrix[pivot_row][j]

        pivot_cols[pivot_row] = col
        pivot_row += 1

    # Identify Free Variables
    free_vars = []
    is_pivot = [False] * num_buttons
    for col in pivot_cols:
        if col != -1:
            is_pivot[col] = True
    
    for j in range(num_buttons):
        if not is_pivot[j]:
            free_vars.append(j)

    # Determine bounds for free variables
    bounds = []
    for f_var in free_vars:
        min_target = 10**9
        affects_any = False
        for affected in buttons[f_var]:
            if affected < len(targets):
                if targets[affected] < min_target:
                    min_target = targets[affected]
                affects_any = True
        
        if not affects_any:
            bounds.append(0)
        else:
            bounds.append(min_target)

    min_total_presses = -1

    # Recursive search for free variables
    def search(depth, current_free_values):
        nonlocal min_total_presses
        
        if depth == len(free_vars):
            current_solution = [0] * num_buttons
            
            # Set free variables
            for i, idx in enumerate(free_vars):
                current_solution[idx] = current_free_values[i]
            
            valid = True
            
            # Solve for pivot variables
            for r in range(num_targets):
                p_col = pivot_cols[r]
                rhs = matrix[r][num_buttons]
                lhs_sum_free = 0.0
                
                for f_idx in free_vars:
                    lhs_sum_free += matrix[r][f_idx] * current_solution[f_idx]
                
                if p_col != -1:
                    val = rhs - lhs_sum_free
                    rounded = round(val)
                    
                    # Check if integer and non-negative
                    if abs(val - rounded) > 1e-5 or rounded < -0.5:
                        valid = False
                        break
                    current_solution[p_col] = int(rounded)
                else:
                    # Zero row check
                    if abs(rhs - lhs_sum_free) > 1e-5:
                        valid = False
                        break
            
            if valid:
                current_sum = sum(current_solution)
                if min_total_presses == -1 or current_sum < min_total_presses:
                    min_total_presses = current_sum
            return

        # Iterate free variable values
        # Optimization: only check small range if bounds are huge?
        # Given puzzle constraints, bounds usually constrain this significantly.
        limit = bounds[depth]
        # In many puzzle inputs, free vars are rare or bounds are small. 
        # If execution is slow, limit might need a cap or different approach.
        for val in range(limit + 1):
            search(depth + 1, current_free_values + [val])

    search(0, [])
    return min_total_presses

def main():
    try:
        with open(os.path.join(os.path.dirname(__file__), 'input.txt'), 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("Error: input.txt not found in the current directory.")
        return

    total_presses = 0

    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        buttons, targets = parse_line(line)
        min_p = solve_machine(buttons, targets)
        
        if min_p != -1:
            total_presses += min_p

    print(f"Total fewest button presses required: {total_presses}")

if __name__ == "__main__":
    main()