# Advent of Code 2026
# Day 2: Fulminating Farmland
# puzzle 2
# Find the total distance this robot travels

from enum import Enum
from pathlib import Path
import argparse

waypoints = dict([('r', 1), ('o', 2), ('y', 3), ('g', 4), ('b', 5), ('v', 6)])
STARTING_POINT = 'r'

def len_to_next_point(start: str, end: str):
    
    len_to_next = 0
    if start == end:
        len_to_next = len(waypoints)
    elif waypoints[end] < waypoints[start]:
        len_to_next = waypoints[end] - waypoints[start] + len(waypoints)
    else:
        len_to_next = waypoints[end] - waypoints[start]
        
    return len_to_next


def process_waypoint(prog: list):
    window = 2 
    total_len = len_to_next_point(STARTING_POINT, prog[0])

    for i in range(len(prog) - window + 1):
        window_val = prog[i : i + window]
        temp_len = len_to_next_point(window_val[0], window_val[1])
        total_len += temp_len      

    return total_len


def main():

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="Input file from AoC")
    args = parser.parse_args()

    with open(args.input) as file:
        program = list(file.read())
    program.pop(-1)

    result = process_waypoint(program)
    print('Puzzle 1 result: ' , result)

    custom_order = 'rvbgyo'
    sorted_program = sorted(program, key=custom_order.index)
    result2 = process_waypoint(sorted_program)
    print('Puzzle 2 result: ', result2)

    return 0


if __name__ == "__main__":
    main()
