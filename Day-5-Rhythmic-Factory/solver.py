# Advent of Code 2026
# Day 4: Rhythmic Factory


import argparse
from pathlib import Path


def add_num(_microwave: str, button: str) -> str:
    num_val = button.rstrip(']').lstrip('[')
    return (_microwave + num_val)


def mult_num(_microwave: str, button: str) -> str:
    striped_button = button.rstrip(']').lstrip('[*')
    num_val = int(_microwave) * int(striped_button)
    return str(num_val)


def div_num(_microwave: str, button: str) -> str:
    striped_button = button.rstrip(']').lstrip('[/')
    return str(int(_microwave) // int(striped_button))


# [A->B]
def swap_num(_microwave: str, button: str) -> str:
    vals = ''
    for i in button:
        if i.isdigit(): vals += i
    return _microwave.replace(vals[0], vals[1])


def oct_num(_microwave: str) -> str:
    oct_val = str(oct(int(_microwave)))
    return oct_val[2:]


def bksp(_microwave: str) -> str:
    ret = ''
    if _microwave == '0':
        ret = _microwave
    elif len(_microwave) == 1:
        ret = '0'
    else:
        ret = _microwave[0:-1]
    return ret


def main():

    parser = argparse.ArgumentParser(description="__doc__")
    parser.add_argument("--input", type=Path, required=True, help="Input file from AoC")
    args = parser.parse_args()

    microwave = '10'


    with open(args.input) as file:
        whole_input = file.readline()
        list_input = whole_input.split()

        for i in list_input:
            print(i)

    return 0


if __name__ == "__main__":
    main()
