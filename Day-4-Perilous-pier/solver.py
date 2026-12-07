# Advent of Code 2026
# Day 4: Perilous Pier

import argparse
from pathlib import Path

HOLE = "?"

def find_bounds(barcode: str):
    barcode_len = len(barcode)
    
    distinct_colors = set(barcode)
    distinct_colors.discard(HOLE)
    number_of_distinct_colors = len(distinct_colors)

    _upper_bound = barcode_len
    _lower_bound = max(1, number_of_distinct_colors)

    return _upper_bound, _lower_bound


def find_period(lower_bound, upper_bound, test_str):
    for instruction_count in range(lower_bound, upper_bound + 1):
        classes = [HOLE] * instruction_count
        valid = True

        for index, color in enumerate(test_str):
            if color == HOLE:
                continue

            slot = index % instruction_count
            if classes[slot] == HOLE:
                classes[slot] = color
            elif classes[slot] != color:
                valid = False
                break
        if valid:
            return instruction_count

def main():

    parser = argparse.ArgumentParser(description="Find the shortest barcode instructions")
    parser.add_argument("--input", type=Path, required=True, help="Input file from AoC")
    args = parser.parse_args()

    count = 0
    part_two_flag = True 

    with open(args.input) as file:
        if not part_two_flag:
            for line in file:
                barcode = line.rstrip('\n')
                if not barcode:
                    continue

                upper_bound, lower_bound = find_bounds(barcode)
                count += find_period(lower_bound, upper_bound, barcode)
        else:
            full_barcode = ''
            for line in file:
                barcode = line.rstrip('\n')
                if not barcode:
                    continue
                full_barcode += barcode

            upper_bound, lower_bound = find_bounds(full_barcode)
            count += find_period(lower_bound, upper_bound, full_barcode)

    print('total count: ', count)
    
    return 0
    
if __name__ == "__main__": 
    main()
