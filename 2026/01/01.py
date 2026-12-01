from collections import Counter
from functools import reduce

# parsing
f = open("exinput.txt", "r")
f = open("input.txt", "r")

lines = f.read().strip().split("\n")
ids = [int(line) for line in lines]
c = Counter(ids)
sorted_by_freq = [k for k, _ in c.most_common()]


def part1():
    res = reduce(lambda acc, x: acc * x, sorted_by_freq[:3])
    print(res)


part1()


def part2():
    res = reduce(lambda acc, x: acc * x, sorted_by_freq[-3:])
    print(res)


part2()
