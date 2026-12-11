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
        # return [list(line) for line in data.split('\n')]

        return data


def process(grid):
    h, w = len(grid), len(grid[0])
    result = 0

    robots = []
    shelters = []
    walls = []

    for r in range(h):
        for c in range(w):
            if grid[r][c] == "@":
                robots.append((r, c))

            if grid[r][c] == "S":
                shelters.append((r, c))

            if grid[r][c] == "#":
                walls.append((r, c))

    for start_r, start_c in robots:
        q = collections.deque([(start_r, start_c, 0)])
        visited = {(start_r, start_c)}

        while q:
            r, c, steps = q.popleft()

            if (r, c) in shelters:
                result += steps
                break

            for nr, nc in [[r - 1, c], [r, c + 1], [r + 1, c], [r, c - 1]]:
                if (
                    not (0 <= nr < h and 0 <= nc < w)
                    or (nr, nc) in walls
                    or (nr, nc) in visited
                ):
                    continue
                q.append((nr, nc, steps + 1))
                visited.add((nr, nc))

    return result


def solve(input_data):
    grids = input_data.split("\n\n")

    result = 1

    for grid in grids:
        result *= process([list(r) for r in grid.split("\n")])

    return result


def main():
    # Get the directory of the current script
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # Construct the input file path relative to the script's location
    input_path = os.path.join(script_dir, "input.txt")
    # input_path = os.path.join(script_dir, "sample_input.txt")

    # Parse input
    parsed_input = parse_input(input_path)

    # Solve and print the solution
    result = solve(parsed_input)
    print(f"Solution for Day 10, Part One: {result}")


if __name__ == "__main__":
    main()
