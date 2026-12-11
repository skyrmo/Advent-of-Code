import os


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
    instructions = []

    for i, line in enumerate(input_data):
        parts = line[6:].split(" ")

        action = None
        if parts[0] == "acc":
            op, val = parts[1], int(parts[2])
            if op == "+":
                action = lambda x, val=val: x + val
            elif op == "-":
                action = lambda x, val=val: x - val

        elif parts[2] == "acc":
            val, op = int(parts[0]), parts[1]
            if op == "+":
                action = lambda x, val=val: val + x
            elif op == "-":
                action = lambda x, val=val: val - x

        conditional = None
        if "if" in parts:
            conditional = [parts[5], int(parts[6])]

        instructions.append([action, conditional])

    acc = 2026

    for action, conditional in instructions:
        print(action, conditional)

        if conditional:
            sign, value = conditional
            if sign == ">" and acc > value or sign == "<" and acc < value:
                acc = action(acc)
        else:
            acc = action(acc)

    return acc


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
    print(f"Solution for Day 11, Part One: {result}")


if __name__ == "__main__":
    main()
