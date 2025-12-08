import os
import math

with open(os.path.join(os.path.dirname(__file__), 'input.txt')) as f:
    data = f.readlines()
    parsed_lines = [line.split() for line in data if line.strip()]

# Part 1:
operator_row = parsed_lines[-1]
number_rows = parsed_lines[:-1]

total = 0

for col_nums, op in zip(zip(*number_rows), operator_row):
    
    values = [int(n) for n in col_nums]
    
    if op == '+':
        total += sum(values)
    elif op == '*':
        total += math.prod(values)

print(f"Grand Total: {total}")


# Part 2:
with open(os.path.join(os.path.dirname(__file__), 'input.txt')) as f:
    lines = [line.replace('\n', '') for line in f.readlines() if line.strip()]

max_width = max(len(line) for line in lines)
padded_lines = [line.ljust(max_width) for line in lines]

columns = list(zip(*padded_lines))

total = 0
current_numbers = []
current_operator = None

for col in columns:
    if all(c == ' ' for c in col):
        if current_numbers:
            if current_operator == '+':
                total += sum(current_numbers)
            elif current_operator == '*':
                total += math.prod(current_numbers)
            
            current_numbers = []
            current_operator = None
        continue

    char_op = col[-1]
    
    digit_chars = col[:-1]
    
    number_str = "".join(digit_chars).strip()
    
    if number_str:
        current_numbers.append(int(number_str))
        
    if char_op in ('+', '*'):
        current_operator = char_op

if current_numbers:
    if current_operator == '+':
        total += sum(current_numbers)
    elif current_operator == '*':
        total += math.prod(current_numbers)

print(f"Grand Total: {total}")