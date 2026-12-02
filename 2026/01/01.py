import sys
from collections import Counter
from functools import reduce
from pathlib import Path


def parse(text):
    lines = text.strip().split("\n")
    ids = [int(line) for line in lines]
    sorted_by_freq = [k for k, _ in Counter(ids).most_common()]
    return sorted_by_freq


def part1(input):
    res = reduce(lambda acc, x: acc * x, input[:3])
    return res


def part2(input):
    res = reduce(lambda acc, x: acc * x, input[-3:])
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
