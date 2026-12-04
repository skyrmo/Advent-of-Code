import collections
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


def process(barcode):
    n = len(barcode)

    for l in range(1, n):
        valid_len = True

        truth = [None] * l

        for i in range(n):
            if barcode[i] == "?":
                continue

            if truth[i % l] is None:
                truth[i % l] = barcode[i]
            elif truth[i % l] != barcode[i]:
                valid_len = False
                break

        if valid_len:
            return l

    return n


def solve(input_data):

    return sum([process(barcode) for barcode in input_data])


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
    print(f"Solution for Day 04, Part One: {result}")


if __name__ == "__main__":
    main()
