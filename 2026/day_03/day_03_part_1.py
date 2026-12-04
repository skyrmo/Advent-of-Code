import collections
import os


def parse_input(file_path):
    # Parse the input file
    with open(file_path, "r") as file:
        # Read the entire file
        data = file.read().strip()

        # 2. Read as a list of lines
        # return data.split('\n')

        # 3. Read as a list of integers
        # return [int(line) for line in data.split('\n')]

        # 4. Read as a list of lists (e.g., for grid-like inputs)
        return [list(line) for line in data.split("\n")]

        return data


def solve(grid):

    h, w = len(grid), len(grid[0])
    result = 0

    for row in grid:
        print(*row)

    candidates = []

    for r in range(h):
        for c in range(w):
            if grid[r][c] == "#":
                candidates.append((r, c))

    for r, c in candidates:
        # min_side = min(w - c, h - r)
        for i in range(1, min(w - c, h - r)):
            if (
                grid[r + i][c] == "#"
                and grid[r][c + i] == "#"
                and grid[r + i][c + i] == "#"
            ):
                result += 1

    return result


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
    print(f"Solution for Day 03, Part One: {result}")


if __name__ == "__main__":
    main()
