# Advent of Code 2026
# Day 4: Rhythmic Factory


import argparse
from pathlib import Path

microwave = ''

def add_num(_microwave: str, button: str) -> list:
    num_val = button.rstrip(']').lstrip('[')
    if len(_microwave) == 0:
        _microwave += num_val
    return _microwave

def main():

    parser = argparse.ArgumentParser(description="__doc__")
    parser.add_argument("--input", type=Path, required=True, help="Input file from AoC")
    args = parser.parse_args()

    with open(args.input) as file:
        whole_input = file.readline()
        list_input = whole_input.split()

        microwave = add_num(microwave, list_input[0])

        print(microwave)


    return 0


if __name__ == "__main__":
    main()
