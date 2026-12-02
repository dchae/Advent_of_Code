# Advent of Code

My [Advent of Code](https://adventofcode.com) solutions.

| Year | Language                  |
| ---- | ------------------------- |
| 2015 | C++, JavaScript           |
| 2021 | Python                    |
| 2022 | Ruby                      |
| 2023 | Ruby                      |
| 2024 | JavaScript                |
| 2025 | Python                    |
| 2026 | Python                    |

Each day lives in `YEAR/DD/`: the solution (`DD.py`), `exinput.txt` (the example),
`input.txt` (my input) and `puzzle.md` (the puzzle text).

## Daily workflow

`./aoc` is a single-file script; it only needs [uv](https://docs.astral.sh/uv/).

```sh
./aoc fetch        # start today's day: solution from templates/, input, example and puzzle.md
./aoc run          # run the latest day on the files in its FILES list
./aoc run -e       # example only (-r: real input only)
./aoc fetch        # again after solving part 1: refresh puzzle.md with part 2
```

All commands take an optional `[year] [day]`, e.g. `./aoc run 2025 3`; a
lone number is a day in the current year. Use
`./aoc fetch -l ruby` or `-l javascript` for another language. A solution also runs
by hand: with no arguments (e.g. from an editor's run-file command, any working
directory) it runs the files in the `FILES` list at the bottom of the solution; comment
out `"input.txt"` there to run the example only. `python3 02.py exinput.txt` runs just
the files named.

## One-time setup

Log in at adventofcode.com, copy the value of the `session` cookie, and save it to
`~/.config/aocd/token` (or export `AOC_SESSION`).

## Not committed

Puzzle inputs and puzzle text are deliberately gitignored, as requested at
<https://adventofcode.com/about>.

Daniel Chae
