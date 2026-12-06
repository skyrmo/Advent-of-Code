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

    adj = defaultdict(list)

    for line in input_data:
        u, l = line.split("-")
        v_list = l.split(",")

        for v in v_list:
            adj[u].append(v)
            adj[v].append(u)

    edges = set()
    for k, v in adj.items():
        # print(k, len(v))
        if len(v) < 4:
            edges.add(k)

    q = deque([edges])
    seen = set()

    while q:
        cur_lvl = q.popleft()

        seen.update(cur_lvl)

        # print(cur_lvl, seen)

        nxt_lvl = set()

        for node in cur_lvl:
            for nbr in adj[node]:
                if nbr in seen:
                    continue
                nxt_lvl.add(nbr)

        if len(nxt_lvl) > 1:
            q.append(nxt_lvl)
        else:
            return nxt_lvl.pop()

    # print(q)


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
