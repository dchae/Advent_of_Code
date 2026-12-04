import sys
from collections import Counter
from functools import reduce
from pathlib import Path


def parse(text: str):
    lines = text.strip().split("\n")
    return lines


# rgbrgbrgbr - rgb
# ?rv - vr

# o??v???y
# o??v?
# ??y

# o??v?
# ??y

# ??bg?v?? -> bg?v
# ??b?????
# ???
# ov??y -> ov__y
# ov???y -> ovyovy

# find the shortest repeating sequence that matches the barcode
# start with the full barcode (stripped of ?'s)
# o??v???y - length 8
# try to reduce the length by moving a character from the end to the next ?
# oy?v?? - length 6 -> oy?v??oy - this works
# o?yv? - length 5 -> o?yv?o?y - this works
# we can't go further from here, the next slot is taken by v and would be the last slot (since hopping one more would consume the last '?')


def overlay(chunks: list[str]):
    # collides if any char at the same position is not the same
    longest_chunk_length = max(len(chunk) for chunk in chunks)
    res = ""

    # for each character
    for i in range(0, longest_chunk_length):
        cur_chars = set(chunk[i] if i < len(chunk) else "?" for chunk in chunks)
        cur_chars.discard("?")
        if len(cur_chars) == 0:
            res += "?"
        elif len(cur_chars) == 1:
            res += next(c for c in cur_chars)
        else:
            raise ValueError()

    return res


def compress(barcode: str):
    barcode = barcode.strip("?")
    if len(barcode) == 0:
        return "?"

    # we can think of compression as limiting the length of the string and forcing the remaining bits to "roll over"
    # the compression is only valid if the overlapping parts "line up" - i.e. two non-"?" values don't collide

    for chunk_size in range(1, len(barcode)):
        chunks = [
            barcode[i : i + chunk_size] for i in range(0, len(barcode), chunk_size)
        ]

        try:
            return overlay(chunks)
        except ValueError:
            pass

    return barcode


def part1(barcodes):

    res = sum(len(compress(barcode)) for barcode in barcodes)
    return res


def part2(input):
    barcode = "".join(input)
    res = len(compress(barcode))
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
