import sys
from collections import Counter
from functools import reduce
from pathlib import Path


def parse(text):
    lines = text.strip().split("\n")
    return lines


def part1(input):
    res = 0
    return res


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
    print("part 1:", part1(input))
    print("part 2:", part2(input))
