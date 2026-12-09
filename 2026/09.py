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


def solve_the_part(data):
    for line in io.StringIO(data):
        print('line: ', line, end='')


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

if not puzzle.answered_a:

    p1_ans = part_one(puzzle.input_data, attempt=False)
    print('\n')
    p1_sample = part_one(example.input_data)
    print('\n')
    assert p1_sample == int(example.answer_a), f"{p1_sample} vs {example.answer_a}"
    p1_ans = part_one(puzzle.input_data, attempt=True)

if not puzzle.answered_b:
    assert part_two(example.input_data) == int(example.answer_b)
    part_two(puzzle.input_data, attempt=True)
