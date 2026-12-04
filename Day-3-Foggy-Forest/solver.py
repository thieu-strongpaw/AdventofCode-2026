# Advent of Code 2026
# Day 3: Foggy Forest
# find the number of squares in the input



from collections import defaultdict
from itertools import combinations, groupby
from math import isqrt
from pathlib import Path
import argparse


def parse_input(path: Path) -> list:
    temp_parsed_input = []
    with open(path) as file:
        count = 0
        for line in file:
            text = line.rstrip('\n')
            for i in range(len(text)):
                if is_tree(text[i]):
                    temp_parsed_input.append((count, i))
            count += 1

    return temp_parsed_input


def is_tree(point: str) -> bool:
    return "#" in point


def group_segments(parsed_input: list) -> list:
    key_func = lambda x: x[0]
    groups = []
    for key, group in groupby(parsed_input, key=lambda x: x[0]):
        groups.append(list(group))
    return groups

def create_segments(parsed_input: list, constraint: int):
    horizontal_groups = []
    vertical_by_column = defaultdict(list)
    for row_points in group_segments(parsed_input):
        if len(row_points) <= constraint:
            horizontal_groups.append(row_points)
        else:
            for row, column in row_points:
                vertical_by_column[column].append((row, column))
    return horizontal_groups, vertical_by_column


def count_squares(parsed_input, horizontal_groups, vertical_by_column):
    trees = set(parsed_input)
    squares = set()
    for row_points in horizontal_groups:
        for (row, col_1), (_, col_2) in combinations(row_points, 2):
            left, right = sorted((col_1, col_2))
            side = right - left

            for other_row in (row - side, row + side):
                if (other_row, left) in trees and (other_row, right) in trees:
                    top = min(row, other_row)
                    squares.add((top, left, side))

    for column_points in vertical_by_column.values():
        for (row_1, column), (row_2, _) in combinations(column_points, 2):
            top, bottom = sorted((row_1, row_2))
            side = bottom - top

            for other_col in (column - side, column + side):
                if (top, other_col) in trees and (bottom, other_col) in trees:
                    left = min(column, other_col)
                    squares.add((top, left, side))

    return len(squares)


def count_rotated_squares(parsed_input):
    trees = set(parsed_input)
    squares = set()

    for a, b in combinations(trees, 2):
        dr = b[0] - a[0]
        dc = b[1] - a[1]
        if dr == 0 or dc == 0:
            continue

        for row_offset, col_offset in ((-dc, dr), (dc, -dr)):
            c = (a[0] + row_offset, a[1] + col_offset)
            d = (b[0] + row_offset, b[1] + col_offset)

            if c in trees and d in trees:
                squares.add(tuple(sorted((a, b, c, d))))

    return len(squares)


def main():
    parser = argparse.ArgumentParser(description="Count squares in the forest")
    parser.add_argument("--input", type=Path, required=True, help="Input file from AoC")
    args = parser.parse_args()

    parsed_input = parse_input(args.input)
    constraint = isqrt(len(parsed_input))
    horizontal_groups, vertical_by_column = create_segments(parsed_input, constraint)

    axis_aligned = count_squares(parsed_input, horizontal_groups, vertical_by_column)
    rotated = count_rotated_squares(parsed_input)
    print(f"Axis-aligned squares: {axis_aligned}")
    print(f"Rotated squares: {rotated}")
    print(f"Total squares: {axis_aligned + rotated}")


if __name__ == "__main__":
    main()
