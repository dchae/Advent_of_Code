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


args = sys.argv[1:]
here = Path(__file__).parent

for path in args or [here / "exinput.txt", here / "input.txt"]:
    path = Path(path)

    if not args and not (path.exists() and path.read_text().strip()):
        print(f"(skipping {path.name}: missing or empty)")
        continue

    input = parse(path.read_text())

    print(f"--- {path.name}")
    print("part 1:", part1(input))
    print("part 2:", part2(input))
