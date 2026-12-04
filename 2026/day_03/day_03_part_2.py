import collections
import os
from itertools import combinations, permutations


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

    candidates = set()

    for r in range(h):
        for c in range(w):
            if grid[r][c] == "#":
                candidates.add((r, c))

    for A, B in combinations(candidates, 2):
        dx, dy = B[0] - A[0], B[1] - A[1]
        px, py = -dy, dx

        for s in (1, -1):  # check both sides of AB
            C = (B[0] + s * px, B[1] + s * py)
            D = (A[0] + s * px, A[1] + s * py)
            if not (
                0 <= C[0] < h and 0 <= C[1] < w and 0 <= D[0] < h and 0 <= D[1] < w
            ):
                continue

            if C in candidates and D in candidates:
                result += 1

    return result // 4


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
