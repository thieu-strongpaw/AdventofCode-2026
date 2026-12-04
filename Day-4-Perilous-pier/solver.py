# Advent of Code 2026
# Day 4: Perilous Pier

from itertools import groupby

test1 = "?rv"
test2 = "???" # all question marks
test3 = "????r??" # only one char and may ?
test4 = "rgbrgbrgbr"

def main():

    hole = "?"
    test = test4

    barcode_len = len(test)
    
    distinct_colors = set(test)
    distinct_colors.discard(hole)
    number_of_distinct_colors = len(distinct_colors)

    upper_bound = barcode_len
    lower_bound = number_of_distinct_colors

    for instruction_count in range(lower_bound, upper_bound + 1):
        classes = [hole] * instruction_count
        valid = True

        for index, color in enumerate(test):
            if color == hole:
                continue

            slot = index % instruction_count
            if classes[slot] == hole:
                classes[slot] = color
            elif classes[slot] != color:
                valid = False
                break
        if valid:
            print(instruction_count)

            valid = True

            for index, color in enumerate(test):
                if color == hole:
                    continue

                slot = index % instruction_count
                if classes[slot] == hole:
                    classes[slot] = color
                elif classes[slot] != color:
                    valid = False
                    break
            if valid:
                print(instruction_count)
                return 0


if __name__ == "__main__": 
    main()
