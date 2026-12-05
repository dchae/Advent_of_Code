import re
import sys
from collections import Counter
from functools import cache, reduce
from pathlib import Path


def parse(text: str):
    lines = text.strip().split("\n")
    return [s.strip("[]") for s in lines[0].split()]


def calculate(ops: list[str], init_val=0):
    val = init_val
    for op in ops:
        if op.isnumeric():
            val *= 10
            val += int(op)
        elif op[0] == "*":
            val *= int(op[1:])
        elif op[0] == "/":
            val //= int(op[1:])
        elif m := re.fullmatch(r"(\d+)\-\>(\d+)", op):
            a = m.group(1)
            b = m.group(2)
            val = int(str(val).replace(a, b))
        elif op == "oct":
            val = int(oct(val)[2:])
        elif op == "bksp":
            val //= 10
        else:
            raise ValueError(f"Unexpected operation: {op}")
    return val if val < 10000 else init_val


def part1(ops: list[str]):
    # The goal is to find every unique value we can reach with at most 3 commands
    # recursively try every combination and keep track of the seen numbers
    # return the size of seen

    seen = set()

    def traverse(sequence: list[str] = [], limit=3):
        if len(sequence) > limit:
            return

        val = calculate(sequence)
        if val not in seen:
            # print(f"{val}: {', '.join(sequence)}")

            seen.add(val)

        for op in ops:
            traverse(sequence + [op], limit)

    traverse()
    return sum(seen)


def part2(ops: list[str]):
    # part two is hard because the number of button presses is unbounded

    # we want to find every possible number under 10000 that we can create with some combination of the given instruction set
    # 1. We could iterate from 0 -> 9999 and try to find the sequence that creates each number
    #       In order for this to work, we'd have to be able to efficiently determine if a number can be represented as some sequence, which seems nontrivial
    # 2. We could continue to traverse recursively, but be smarter about how we break down the problem
    #       Can we cache things better?
    #
    # Thinking
    # each step of the recursive traversal produces some value
    # if the value is more than 4 digits, it is invalid
    # if that value has been seen before, we have already tried every combination from that point

    # problem rn is really just max recursion error, just solve with while loop

    seen = set([0])

    noop = False
    while not noop:
        noop = True

        new_seen = set()
        for val in seen:
            for op in ops:
                new_val = calculate([op], val)
                # print(f"{val=}, {op=}, {new_val=}")
                if new_val not in seen:
                    noop = False
                    new_seen.add(new_val)
                    # print(new_val)

        seen |= new_seen

    return sum(seen)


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
