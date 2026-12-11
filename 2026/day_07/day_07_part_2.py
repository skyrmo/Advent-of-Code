import collections
import os


def parse_input(file_path):
    # Parse the input file
    with open(file_path, "r") as file:
        # Read the entire file
        data = file.read().strip()

        # 2. Read as a list of lines
        return data.split("\n")

        return data


def process(input_data):

    instructions = {}
    adj = collections.defaultdict(list)
    in_degrees = collections.defaultdict(set)

    for line in input_data:
        key, remainder = line.split(" is ")
        print(key, remainder)

        if "between" in remainder:
            nbr1, nbr2 = remainder[8:].split(" and ")

            adj[nbr1].append(key)
            adj[nbr2].append(key)

            in_degrees[key].add(nbr1)
            in_degrees[key].add(nbr2)

            instructions[key] = ["between", (nbr1, nbr2)]

        elif "from" in remainder:
            adjustments, nbr = remainder.split(" from ")

            adjustments = [int(x) for x in adjustments.split(",")]

            adj[nbr].append(key)

            in_degrees[key].add(nbr)

            instructions[key] = ["from", adjustments, nbr]

        elif "at" in remainder:
            position = [int(x) for x in remainder.split("at ")[1].split(",")]

            in_degrees[key] = set()

            instructions[key] = ["at", position]

    return adj, in_degrees, instructions


def solve(input_data):

    adj, in_degrees, instructions = process(input_data)

    print("in_degrees", "-----------")
    print(in_degrees)
    print("instructions", "---------")
    print(instructions)

    topo_sorted = []

    valid_nodes = set()

    q = collections.deque(["SHOVEL"])
    valid_nodes.add("SHOVEL")
    while q:
        node = q.popleft()

        for nbr in in_degrees[node]:
            if nbr in valid_nodes:
                continue
            valid_nodes.add(nbr)
            q.append(nbr)

    filtered = {
        node: [n for n in neighbors if n in valid_nodes]
        for node, neighbors in in_degrees.items()
        if node in valid_nodes
    }

    print("filtered", "-------")
    print(filtered)

    while len(filtered) > 0:
        zero_in_degree = []
        for k, v in filtered.items():
            if len(v) == 0:
                zero_in_degree.append(k)

        if not zero_in_degree:
            raise ValueError(f"Cycle found among: {list(filtered.keys())}")

        for node in zero_in_degree:
            del filtered[node]

            topo_sorted.append(node)

            for nbr in adj[node]:
                if nbr in filtered:
                    filtered[nbr].remove(node)

    print("topo_sorted", "-------")
    print(topo_sorted)
    positions = {}

    for node in topo_sorted:
        inst = instructions[node][0]

        if inst == "at":
            position = instructions[node][1]
            # print(node, "----->", position)
            positions[node] = position

        elif inst == "from":
            adjustment = instructions[node][1]
            nbr = instructions[node][2]
            # print(node, "----->", adjustment, nbr)
            nbr_position = positions[nbr]
            positions[node] = [
                nbr_position[0] + adjustment[0],
                nbr_position[1] + adjustment[1],
            ]

        elif inst == "between":
            nbr1 = instructions[node][1][0]
            nbr2 = instructions[node][1][1]

            nbr1_pos = positions[nbr1]
            nbr2_pos = positions[nbr2]

            positions[node] = [
                (nbr1_pos[0] + nbr2_pos[0]) // 2,
                (nbr1_pos[1] + nbr2_pos[1]) // 2,
            ]

    print(positions)

    return positions["SHOVEL"]


#
#     print(zero_in_degree)
#     print(in_degrees)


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
    print(f"Solution for Day 07, Part One: {result}")


if __name__ == "__main__":
    main()
