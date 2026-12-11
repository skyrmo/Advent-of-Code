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


def solve(input_data):
    seed = "spwrnjck"
    start = 1680
    pw_len = 16
    # seed = "abcde"
    # start = 60
    # pw_len = 8
    pw = list(seed)

    i = 1
    while len(pw) < start + pw_len:
        pw += pw[i - 1 : i + i - 1][::-1]
        print(i, pw)
        i += 1
    return "".join(pw[start - 1 : start + pw_len - 1])


def main():
    # Get the directory of the current script
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # Construct the input file path relative to the script's location
    input_path = os.path.join(script_dir, "input.txt")

    # Parse input
    parsed_input = parse_input(input_path)

    # Solve and print the solution
    result = solve(parsed_input)
    print(f"Solution for Day 08, Part One: {result}")


if __name__ == "__main__":
    main()
