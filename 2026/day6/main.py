from collections import defaultdict

def getInput():
    with open("input.txt", 'r') as f:
        return f.read().splitlines()

def solve():
    instructions = getInput()
    adj = defaultdict(set)
    for instruction in instructions:
        src, dest = instruction.split('-')
        for d in dest.split(','):
            adj[int(src)].add(int(d))
            adj[int(d)].add(int(src))
    return adj

def solve1(adj):
    # basically all corner nodes have 2 neighbours, edge node have 3 neighbours, and inner nodes have 4 neighbours

    # after peeling out all nodes, only one node will left, i.e., middle node, which we need to return
    while len(adj) > 1:
        # looping over adjacency list, and marking out all outer (non-inner) nodes 
        outer_layer = [node for node, neighbour in adj.items() if len(neighbour) < 4]

        for node in outer_layer:
            # removing the node from its neighbours' neighbour set (so no invalid references remain to this now not existing node)
            for neighbour in adj[node]:
                adj[neighbour].discard(node)
            # removing the node from the adjacency list
            del adj[node]

    # iter(adj) returns an iterator over the keys of the dictionary, and next() returns the first key from that iterator, which is the last remaining node in the adjacency list.
    return next(iter(adj))

def solve2(adj):
    corners = [node for node, neighbour in adj.items() if len(neighbour) == 2]
    # basically we can take any corner node (with it's two neighbours, n1 and n2), place it at any corner (taken (0, 0) here)
    # we are allowed to choose any corner, because grid can be rotated
    start = corners[0]
    n1, n2 = adj[start]

    # placing the corner node at (0, 0), and it's two neighbours at (0, 1) and (1, 0) respectively
    # if we have switched places of n1 and n2, we can simply flip (transpose) the grid, which is allowed as per the problem statement 
    grid = {
        (0, 0): start,
        (0, 1): n1,
        (1, 0): n2
    }
    placed = {start, n1, n2}

    c = 1
    while len(adj[grid[(0, c)]]) > 2:
        # list out all neighbours of the current node (grid[(0, c)]) and pick the next neighbour which is not already placed and has at most 3 neighbours (i.e., it is either an edge node or a corner node)
        # `next()` function returns the first neighbour that satisfies the above condition
        nxt = next(neighbour_node for neighbour_node in adj[grid[(0, c)]] if neighbour_node not in placed and len(adj[neighbour_node]) <= 3)
        # adding the next node to the grid at position (0, c+1)
        c += 1
        grid[(0, c)] = nxt
        placed.add(nxt)
    width = c+1

    r = 1
    while len(adj[grid[(r, 0)]]) > 2:
        # do similar to what we did for the first row, but now for the first column
        nxt = next(neighbour_node for neighbour_node in adj[grid[(r, 0)]] if neighbour_node not in placed and len(adj[neighbour_node]) <= 3)
        r += 1
        grid[(r, 0)] = nxt
        placed.add(nxt)
    height = r+1

    # now we have the width and height of the grid, we can fill in the rest of the grid
    for r in range(1, height):
        for c in range(1, width):
            # for each cell in the grid, we can find the next node by looking at the neighbours of the node above it (grid[(i-1, j)]) and the node to the left of it (grid[(i, j-1)])
            # we can take the intersection of these two sets of neighbours to find the next node
            nxt = next(neighbour_node for neighbour_node in adj[grid[(r-1, c)]].intersection(adj[grid[(r, c-1)]]) if neighbour_node not in placed)
            grid[(r, c)] = nxt
            placed.add(nxt)

    def get_orientations(g, h, w):
        # Base (0 deg)
        yield {node: (r, c) for (r, c), node in g.items()}
        # Flip Horizontal
        yield {node: (r, w - 1 - c) for (r, c), node in g.items()}
        # Flip Vertical
        yield {node: (h - 1 - r, c) for (r, c), node in g.items()}
        # Rotate 180 deg
        yield {node: (h - 1 - r, w - 1 - c) for (r, c), node in g.items()}
        # Transpose (Flip Main Diagonal)
        yield {node: (c, r) for (r, c), node in g.items()}
        # Rotate 90 deg clockwise
        yield {node: (c, h - 1 - r) for (r, c), node in g.items()}
        # Rotate 270 deg clockwise
        yield {node: (w - 1 - c, r) for (r, c), node in g.items()}
        # Flip Anti-Diagonal
        yield {node: (w - 1 - c, h - 1 - r) for (r, c), node in g.items()}

    targets = [(1, (47, 30)), (2, (29, 59)), (3, (56, 35))]

    # Match against 3 known coordinates using relative offsets
    for oriented_pos in get_orientations(grid, height, width):
        # Calculate the row and column shift needed to put light 1 at (47, 30)
        r1, c1 = oriented_pos[1]
        dr = 47 - r1
        dc = 30 - c1

        # Check if that exact same shift puts lights 2 and 3 at their target spots
        if all((oriented_pos[node][0] + dr, oriented_pos[node][1] + dc) == target 
               for node, target in targets):
            r2026, c2026 = oriented_pos[2026]
            return f"{r2026 + dr},{c2026 + dc}"


adj = solve()
print(solve1(adj))
adj = solve()
print(solve2(adj))