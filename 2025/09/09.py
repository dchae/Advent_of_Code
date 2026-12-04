import sys
from collections import Counter
from functools import reduce
from math import inf, sqrt
from pathlib import Path


def parse(text: str):
    lines = text.strip().split("\n")
    coords = [tuple(int(s) for s in line.split(",")) for line in lines]
    return coords


def get_distance(coord1: tuple[int, int], coord2: tuple[int, int]):
    x1, y1 = coord1
    x2, y2 = coord2
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


def get_area(coord1, coord2):
    x1, y1 = coord1
    x2, y2 = coord2
    return (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)


def part1(input):
    # find the two points that are furthest apart
    best = ((0, 0), (0, 0), 0)

    for i in range(len(input)):
        x = input[i]
        for j in range(i + 1, len(input)):
            y = input[j]
            area = get_area(x, y)

            if area > best[2]:
                best = x, y, area

    return best[2]


def part2(input):
    res = 0
    return res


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
