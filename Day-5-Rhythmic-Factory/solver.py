# Advent of Code 2026
# Day 5: Rhythmic Factory


import argparse
from collections import deque
from itertools import product
from pathlib import Path


def add_num(_microwave: str, button: str) -> str:
    num_val = button.rstrip(']').lstrip('[')
    if _microwave == '0':
        return num_val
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
# [9] [bksp] [*9] [/2] [*5] [oct] [1->9] [0->2] [3]

def parse_input(microwave: str, _button: str) -> str:
    if _button in ('[9]', '[3]'):
        return add_num(microwave, _button)
    elif _button in ('[*5]', '[*9]'):
        return mult_num(microwave, _button)
    elif _button == '[/2]':
        return div_num(microwave, _button)
    elif _button in ('[1->9]', '[0->2]'):
        return swap_num(microwave, _button)
    elif _button == '[oct]':
        return oct_num(microwave)
    elif _button == '[bksp]':
        return bksp(microwave)

    raise ValueError(f'Unknown button: {_button}')


def main():

    parser = argparse.ArgumentParser(description="Sum the reachable microwave displays")
    parser.add_argument("--input", type=Path, required=True, help="Input file from AoC")
    args = parser.parse_args()

    with open(args.input) as file:
        whole_input = file.readline()
        list_input = whole_input.split()

    reachable = {0}
    for press_count in range(1, 4):
        for buttons in product(list_input, repeat=press_count):
            microwave = '0'
            for button in buttons:
                microwave = parse_input(microwave, button)
            reachable.add(int(microwave))


    print("Part 1: ", sum(reachable))

    reachable = {0}
    pending = deque([0])

    while pending: 
        microwave = str(pending.popleft())

        for button in list_input:
            next_value = int(parse_input(microwave, button ))

            if next_value >= 10_000 or next_value in reachable:
                continue

            reachable.add(next_value)
            pending.append(next_value)

    print("Part 2: ", sum(reachable))
    
    return 0


if __name__ == "__main__":
    main()

