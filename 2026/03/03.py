import sys
from collections import Counter
from functools import reduce
from math import sqrt
from pathlib import Path


def parse(text: str):
    lines = text.strip().split("\n")
    return lines


TREE = "#"


def part1(grid):
    count = 0  # count the number of top left trees

    for y in range(len(grid)):
        for x in range(len(grid[y])):
            # find top left tree
            top_left = grid[y][x]
            if top_left != TREE:
                continue

            # find top right tree
            i = x + 1
            while i < len(grid[y]):
                top_right = grid[y][i]
                if top_right == TREE:
                    side_length = i - x
                    if y + side_length >= len(grid):
                        break
                    # find bottom left and bottom right trees
                    bottom_left = grid[y + side_length][x]
                    bottom_right = grid[y + side_length][i]
                    if bottom_left == TREE and bottom_right == TREE:
                        count += 1
                        # print(
                        #     f"top_left: {y}, {x}; top_right: {y}, {i}; bottom_left: {y + side_length}, {x}; bottom_right: {y + side_length}, {i}"
                        # )
                i += 1

    return count


def get_distance(coord1: tuple[int, int], coord2: tuple[int, int]):
    x1, y1 = coord1
    x2, y2 = coord2
    return abs(x1 - x2) + abs(y1 - y2)


def part2(grid):
    def print_square(*coords):
        for y in range(len(grid)):
            line = ""
            for x in range(len(grid[y])):
                for a, b in coords:
                    if x == a and y == b:
                        line += "^" if grid[y][x] == TREE else "-"
                        break
                else:
                    line += grid[y][x]
            print(line)
        print()

    def get_count_of_squares(y: int, x: int):
        count = 0
        # print(f"{y=}, {x=}")

        # find top right
        y_range = len(grid[y]) - x
        for y2 in range(max(0, y - y_range), min(len(grid), y + y_range)):
            # print(f"{y2=}")
            for x2 in range(x + 1, len(grid[y])):
                # for any cell that is to the right of top left, but never more above/below than right:

                top_right = grid[y2][x2]
                if top_right != TREE:
                    continue
                # print(f"{x2=}")

                # find the vector to that
                y_delta, x_delta = y2 - y, x2 - x

                # print(f"{y_delta=}, {x_delta=}")

                # y_delta is positive when top_right is below top_left, else negative
                if y_delta > x_delta or (y_delta < 0 and abs(y_delta) >= x_delta):
                    continue

                # confirm if squares exist for the flipped vectors (bottom left and bottom right)
                if (
                    y + x_delta < 0
                    or y + x_delta >= len(grid)
                    or x - y_delta < 0
                    or x - y_delta >= len(grid[0])
                    or y2 + x_delta < 0
                    or y2 + x_delta >= len(grid)
                    or x2 - y_delta < 0
                    or x2 - y_delta >= len(grid[0])
                ):
                    continue

                bot_left = grid[y + x_delta][x - y_delta]
                # print(x2 - y_delta)
                bot_right = grid[y2 + x_delta][x2 - y_delta]

                if bot_left == TREE and bot_right == TREE:
                    count += 1
                    # print_square(
                    #     (x, y),
                    #     (x2, y2),
                    #     (x - y_delta, y + x_delta),
                    #     (x2 - y_delta, y2 + x_delta),
                    # )

        return count

    count = 0  # count the number of top left trees - includes northmost tip of diamond, not westmost

    for y in range(len(grid)):
        for x in range(len(grid[y])):
            # find top left tree
            if grid[y][x] == TREE:
                count += get_count_of_squares(y, x)

    return count


FILES = [
    "exinput.txt",
    "input.txt",
]

for name in sys.argv[1:] or FILES:
    input = parse((Path(__file__).parent / name).read_text())

    print(f"--- {name}")
    print("part 1:")
    print(part1(input))
    print("part 2:")
    print(part2(input))
