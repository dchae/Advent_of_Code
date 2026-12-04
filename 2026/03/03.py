import sys
from collections import Counter
from functools import reduce
from math import sqrt
from pathlib import Path

TREE = "#"


def parse(text: str):
    grid = text.strip().split("\n")

    trees = set(
        (x, y)
        for y in range(len(grid))
        for x in range(len(grid[y]))
        if grid[y][x] == TREE
    )

    height = len(grid)
    width = len(grid[0])
    return trees, height, width


def part1(trees: set[tuple[int, int]], height, width):
    count = 0  # count the number of top left trees

    for x, y in trees:
        # find top right tree
        for i in range(x + 1, width):
            if (i, y) in trees:
                side_length = i - x
                if y + side_length >= height:
                    break
                # find bottom left and bottom right trees
                bottom_left = (x, y + side_length)
                bottom_right = (i, y + side_length)
                if bottom_left in trees and bottom_right in trees:
                    count += 1

    return count


def get_distance(coord1: tuple[int, int], coord2: tuple[int, int]):
    x1, y1 = coord1
    x2, y2 = coord2
    return abs(x1 - x2) + abs(y1 - y2)


def part2(trees, height, width):
    count = 0  # count the number of top left trees

    for x, y in trees:
        # find the single tree in the bottom right quadrant from the "root" tree

        for y2 in range(y, height):
            for x2 in range(x + 1, width):

                if (x2, y2) not in trees:
                    continue

                # find the vector to the tree in this quadrant
                dx, dy = x2 - x, y2 - y

                x3, y3 = x - dy, y + dx
                x4, y4 = x2 - dy, y2 + dx

                if (x3, y3) in trees and (x4, y4) in trees:
                    count += 1

    return count


FILES = [
    # "exinput.txt",
    "input.txt",
]

for name in sys.argv[1:] or FILES:
    input = parse((Path(__file__).parent / name).read_text())

    print(f"--- {name}")
    print("part 1:")
    print(part1(*input))
    print("part 2:")
    print(part2(*input))
