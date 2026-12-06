import os
from collections import defaultdict, deque


def parse_input(file_path):
    # Parse the input file
    with open(file_path, "r") as file:
        # Read the entire file
        data = file.read().strip()

        # 2. Read as a list of lines
        return data.split("\n")

        # 3. Read as a list of integers
        # return [int(line) for line in data.split('\n')]

        # 4. Read as a list of lists (e.g., for grid-like inputs)
        # return [list(line) for line in data.split('\n')]

        return data


def solve(input_data):
    h, w = 41, 41

    adj = defaultdict(list)
    for line in input_data:
        u, l = line.split("-")
        v_list = l.split(",")

        for v in v_list:
            adj[u].append(v)
            adj[v].append(u)

    grid = [[0] * w for _ in range(h)]

    corner = -1
    for k, v in adj.items():
        if len(v) == 2:
            corner = k
            break

    grid[0][0] = corner

    seen = set()
    seen.add(corner)

    first_nbr = adj[corner][0]

    q = deque([(first_nbr, 1)])
    seen.add(first_nbr)

    while q:
        node, c = q.popleft()

        grid[0][c] = node

        if len(adj[node]) == 2:
            break

        for nbr in adj[node]:
            if len(adj[nbr]) > 3:
                continue

            if nbr in seen:
                continue

            q.append((nbr, c + 1))
            seen.add(nbr)

    for r in range(1, h):
        for c in range(w):
            above = grid[r - 1][c]
            below = next(nbr for nbr in adj[above] if nbr not in seen)
            grid[r][c] = below
            seen.add(below)

    out = []
    g = grid
    for _ in range(4):
        g = [list(r) for r in zip(*g[::-1])]  # rotate 90°
        out.append(g)
        out.append([r[::-1] for r in g])  # flip it

    targets = {"1": (30, 47), "2": (59, 29), "3": (35, 56)}

    dr, dc, best = None, None, None
    for g in out:
        offsets = {
            (targets[g[r][c]][0] - r, targets[g[r][c]][1] - c)
            for r in range(h)
            for c in range(w)
            if g[r][c] in targets
        }

        if len(offsets) == 1:
            (dr, dc), best = offsets.pop(), g
            break

    for r in range(h):
        for c in range(w):
            if best[r][c] == "2026":
                return [c + dc, r + dr]


def main():
    # Get the directory of the current script
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # Construct the input file path relative to the script's location
    # input_path = os.path.join(script_dir, "sample_input.txt")
    input_path = os.path.join(script_dir, "input.txt")

    # Parse input
    parsed_input = parse_input(input_path)

    # Solve and print the solution
    result = solve(parsed_input)
    print(f"Solution for Day 06, Part One: {result}")


if __name__ == "__main__":
    main()
