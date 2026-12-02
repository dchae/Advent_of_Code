import sys
from collections import Counter
from functools import reduce
from pathlib import Path


def parse(text: str):
    program = text.strip()
    return program


base = "roygbv"


def rotate_base(char):
    i = base.index(char)
    return base[i + 1 :] + base[0 : i + 1]


def part1(input):
    pos = 0

    for c in input:
        cur = base[pos % len(base)]
        rotated = rotate_base(cur)
        delta = rotated.index(c) + 1
        pos += delta

    return pos


def part2(input: str):
    available_instructions = Counter(input)

    pos = 0
    rearranged = ""

    while available_instructions:
        # order possible instructions based on how far they take the robot
        cur = base[pos % len(base)]
        rotated = rotate_base(cur)

        for i, c in enumerate(rotated[::-1]):
            if available_instructions[c]:
                pos += 6 - i
                rearranged += c
                available_instructions[c] -= 1

                if not available_instructions[c]:
                    del available_instructions[c]

                break

        cur_char = base[pos % len(base)]

    return pos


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
