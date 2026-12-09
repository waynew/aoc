# /// script
# dependencies = ['advent-of-code-data', 'pudb']
# ///
import io
import logging
from collections import Counter, namedtuple
from itertools import *

from aocd import get_puzzle, submit

logging.basicConfig(level=logging.DEBUG, filename="/tmp/aoc.log")

DAY = 9
YEAR = 2026
log = logging.getLogger(f"day{DAY:02}")

puzzle = get_puzzle(year=YEAR, day=DAY)

PRINT_TIME_MICROSECONDS = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
        '.': 0,
        '#': 0,
}


def grid_microseconds(grid):
    total_microseconds = 0
    for i, row in enumerate(grid):
        row_factor = i
        for j, col in enumerate(row):
            col_factor = 1000*j
            μs = PRINT_TIME_MICROSECONDS[col] * (1 + row_factor + col_factor)
            total_microseconds += μs
    return total_microseconds


def data_to_grid(data):
    grid = []
    for line in io.StringIO(data):
        grid.append(list(line.strip()))
    return grid


def display_grid(grid):
    print('\n')
    for row in grid:
        print(''.join(row))
    print('\n')


def solve_the_part(data):
    grid = data_to_grid(data)
    display_grid(data)
    #grid_microseconds(grid)


def part_one(data, attempt=False):
    solve_the_part(data)
    result = None
    if attempt:
        submit(result, part="a", day=DAY, year=YEAR, reopen=False)
    return result


def part_two(data, attempt=False):
    result = None
    if attempt:
        submit(result, part="b", day=DAY, year=YEAR, reopen=False)
    return result


example = puzzle.examples[0]

fnord = '''
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J
'''.strip()

if not puzzle.answered_a:

    p1_ans = part_one(puzzle.input_data, attempt=False)
    print('\n')
    p1_sample = part_one(example.input_data)
    print('\n')
    print(data_to_grid('F-7\n|#|\nL-J'))
    print(grid_microseconds(data_to_grid('F-7\n|#|\nL-J')))
    print(grid_microseconds(data_to_grid(fnord)))
    print(display_grid(data_to_grid(fnord)))
    assert p1_sample == int(example.answer_a), f"{p1_sample} vs {example.answer_a}"
    p1_ans = part_one(puzzle.input_data, attempt=True)

if not puzzle.answered_b:
    assert part_two(example.input_data) == int(example.answer_b)
    part_two(puzzle.input_data, attempt=True)
