# /// script
# dependencies = ['advent-of-code-data']
# ///
import io
import logging
from collections import Counter, namedtuple
from itertools import *

from aocd import get_puzzle, submit

logging.basicConfig(level=logging.DEBUG, filename="/tmp/aoc.log")

DAY = 7
YEAR = 2026

log = logging.getLogger(f"day{DAY:02}")
puzzle = get_puzzle(year=YEAR, day=DAY)


def part_one(data, attempt=False):
    print(data)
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

log.debug("hey")
if not puzzle.answered_a:
    assert part_one(example.input_data) == example.answer_a
    part_one(puzzle.input_data, attempt=True)

if not puzzle.answered_b:
    assert part_two(example.input_data) == int(example.answer_b)
    part_two(puzzle.input_data, attempt=True)
