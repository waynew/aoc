# /// script
# dependencies = ['advent-of-code-data']
# ///
from collections import Counter, namedtuple
import logging
import io

from itertools import *
from aocd import get_puzzle, submit

logging.basicConfig(level=logging.DEBUG, filename='/tmp/aoc.log')
log = logging.getLogger('day05')

DAY = 5
YEAR = 2026

puzzle = get_puzzle(year=YEAR, day=DAY)
log.debug(f'Got puzzle input weith {len(puzzle.examples)} examples')


def part_one(data, attempt=False):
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

assert part_one(example.input_data) == int(example.answer_a)
part_one(puzzle.input_data, attempt=True)

assert part_two(example.input_data) == int(example.answer_b)
part_two(puzzle.input_data, attempt=True)
