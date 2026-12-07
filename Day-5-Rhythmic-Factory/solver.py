# Advent of Code 2026
# Day 4: Rhythmic Factory


import argparse
from pathlib import Path


def add_num(_microwave: str, button: str) -> str:
    num_val = button.rstrip(']').lstrip('[')
    return (_microwave + num_val)[-3:]


def mult_num(_microwave: str, button: str) -> str:
    num_val = button.rstrip(']').lstrip('[*')
    num_val = int(_microwave) * int(num_val)
    return str(num_val)


def main():

    parser = argparse.ArgumentParser(description="__doc__")
    parser.add_argument("--input", type=Path, required=True, help="Input file from AoC")
    args = parser.parse_args()

    microwave = '4'


    with open(args.input) as file:
        whole_input = file.readline()
        list_input = whole_input.split()

        microwave = mult_num(microwave, '[*5]')
        print(microwave)


    return 0


if __name__ == "__main__":
    main()
