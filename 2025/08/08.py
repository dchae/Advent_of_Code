import sys
from collections import Counter
from functools import reduce
from math import sqrt
from pathlib import Path


def parse(text):
    lines = text.strip().split("\n")
    coords = [tuple(int(s) for s in line.split(",")) for line in lines]
    return coords


def get_distance(coord1: tuple[int, int, int], coord2: tuple[int, int, int]):
    x1, y1, z1 = coord1
    x2, y2, z2 = coord2
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2 + (z1 - z2) ** 2)


def get_sorted_pairs(coordinates):
    pairs_to_distances = {}

    for i in range(len(coordinates)):
        coord1 = coordinates[i]
        for j in range(i + 1, len(coordinates)):
            coord2 = coordinates[j]
            distance = get_distance(coord1, coord2)
            pairs_to_distances[
                (
                    coord1,
                    coord2,
                )
            ] = distance

    sorted_pairs = sorted(pairs_to_distances.items(), key=lambda x: x[1])

    return sorted_pairs


def part1(coordinates, n=10):
    # connect pairs of junction boxes
    sorted_pairs = get_sorted_pairs(coordinates)

    circuits = [set([coord]) for coord in coordinates]
    for (a, b), distance in sorted_pairs[:n]:
        # find the two circuits with a and b
        #   if they are the same circuit, do nothing
        #   else join them

        a_circuit = next(c for c in circuits if a in c)
        b_circuit = next(c for c in circuits if b in c)

        if a_circuit == b_circuit:
            continue
        a_circuit.update(b_circuit)
        circuits.remove(b_circuit)

    sorted_lens = sorted([len(c) for c in circuits], reverse=True)
    return reduce(lambda acc, x: acc * x, sorted_lens[:3])


def part2(coordinates):
    # connect pairs of junction boxes
    sorted_pairs = get_sorted_pairs(coordinates)

    circuits = [set([coord]) for coord in coordinates]
    for (a, b), distance in sorted_pairs:
        # find the two circuits with a and b
        #   if they are the same circuit, do nothing
        #   else join them

        a_circuit = next(c for c in circuits if a in c)
        b_circuit = next(c for c in circuits if b in c)

        if a_circuit == b_circuit:
            continue
        a_circuit.update(b_circuit)
        circuits.remove(b_circuit)

        if len(circuits) == 1:
            print(f"{a=}, {b=}")
            return a[0] * b[0]


FILES = [
    "exinput.txt",
    "input.txt",
]

for i, name in enumerate(sys.argv[1:] or FILES):
    input = parse((Path(__file__).parent / name).read_text())

    print(f"--- {name}")
    print("part 1:", part1(input, n=1000 if i else 10))
    print("part 2:", part2(input))
