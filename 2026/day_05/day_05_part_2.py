# import collections
import os
import re
import sys
from functools import cache

sys.setrecursionlimit(10_000)

result = set()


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


@cache
def top_down(val: int, instructions: tuple[str]):

    if len(str(val)) > 4:
        return

    for inst in instructions:
        temp_val = val
        #         # print(inst, val)
        if inst == "bksp":
            vs = str(temp_val)
            if len(vs) <= 1:
                temp_val = 0
            else:
                temp_val = int(vs[:-1])

        elif "->" in inst:
            a, b = inst.split("->")

            val_list = list(str(temp_val))

            for i, c in enumerate(val_list):
                if c == a:
                    val_list[i] = b

            temp_val = int("".join(val_list))

        elif inst == "oct":
            temp_val = int(format(val, "o"))

        elif "/" in inst:
            a = int(inst.split("/")[1])
            temp_val //= a

        elif "*" in inst:
            a = int(inst.split("*")[1])
            temp_val *= a

        else:
            temp_val = int(str(temp_val) + inst)

        if len(str(temp_val)) > 4 or temp_val in result:
            continue

        result.add(temp_val)

        top_down(temp_val, instructions)


def solve(input_data):

    instructions = tuple(re.compile(r"\[(.*?)\]").findall(input_data))

    top_down(0, instructions)

    return sum(result)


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
    print(f"Solution for Day 05, Part One: {result}")


if __name__ == "__main__":
    main()
