# Advent of Code 2026
# puzzle 1
# find the top three most common intigers in a list
# multiply these intigers to find the answer

from pathlib import Path
import argparse

def find_top_three(IDs: list):
    id_occurs = {}

    for i in IDs:
        if i not in id_occurs:
            id_occurs[i] = 1
        else:
            id_occurs[i] += 1
    return id_occurs


def mult_top_three(id_dic: dict):

    top_three = dict(sorted(id_dic.items(), key=lambda item: item[1], reverse=True))
    top_three_key = list(top_three)
    result = top_three_key[0] * top_three_key[1] * top_three_key[2]
    return result


def mult_bottom_three(id_dic: dict):

    top_three = dict(sorted(id_dic.items(), key=lambda item: item[1]))
    top_three_key = list(top_three)
    result = top_three_key[0] * top_three_key[1] * top_three_key[2]
    return result


def main():

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="Input file from AoC")
    args = parser.parse_args()

    with open(args.input) as file:
        lines = [line.rstrip() for line in file]
    lines = [int(i) for i in lines]

    
    id_in_dict = find_top_three(lines)
    result = mult_top_three(id_in_dict)

    result_2 = mult_bottom_three(id_in_dict)


    print("The result to part 1: ", result)
    print("Part two's result is: ", result_2)

    return 0

if __name__ == "__main__":
    main()
