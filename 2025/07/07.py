import re
from functools import reduce, cache

f = open("exinput.txt", "r")
f = open("input.txt", "r")

input = [list(line) for line in f.read().strip().split("\n")]
# print(f"{grid=}")


def part1():
    res = 0
    grid = [row.copy() for row in input]

    for row in range(1, len(grid)):
        for col in range(len(grid[row])):
            if grid[row - 1][col] in ["|", "S"]:
                if grid[row][col] == ".":
                    grid[row][col] = "|"
                elif grid[row][col] == "^":
                    grid[row][col - 1] = "|"
                    grid[row][col + 1] = "|"
                    res += 1

    print(f"part1: {res=}")


part1()


def find_start(grid):
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == "S":
                return (row, col)
    raise ValueError("Start position not found")


def part2():
    # how many different ways are there to get to the last row from S
    py, px = find_start(input)

    @cache
    def number_of_paths_to_end_from(py, px):
        if py == len(input) - 1:
            return 1
        if input[py][px] == ".":
            return number_of_paths_to_end_from(py + 1, px)
        if input[py][px] == "^":
            return number_of_paths_to_end_from(
                py + 1, px - 1
            ) + number_of_paths_to_end_from(py + 1, px + 1)
        raise ValueError("Invalid position")

    res = number_of_paths_to_end_from(py + 1, px)
    print(f"part2: {res=}")


part2()
