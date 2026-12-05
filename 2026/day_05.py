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

def apply_func(button, value):
    match button:
        case '[bksp]':
            return value // 10
        case '[oct]':
            return int(oct(value)[2:])
        case btn if btn.startswith('[*'):
            a = int(btn[2:-1])
            return value * a
        case btn if btn.startswith('[/'):
            a = int(btn[2:-1])
            return value // a
        case btn if '->' in btn:
            a,_,b = btn.partition('->')
            a = a[1:]
            b = b[:-1]
            return int(str(value).replace(a,b))
        case _:
            a = int(button[1:-1])
            return value * 10 + a

def possible_states(buttons, state=0, presses_left=0):
    states = [apply_func(button, state) for button in buttons]
    log.debug(f"left: {presses_left} buttons: {buttons} states: {states}")
    if presses_left <= 1:
        return states

    for state in states:
        states.extend(possible_states(buttons, state=state, presses_left=presses_left-1))
    log.debug(f"possible states here? {states}")
    return states


def part_one(data, attempt=False):
    states = possible_states(buttons=data.strip().split(), presses_left=3)
    log.debug(f"States: {states}")
    states = set(states)
    result = len(states)
    if attempt:
        submit(result, part="a", day=DAY, year=YEAR, reopen=False)
    return result


def part_two(data, attempt=False):
    result = None
    if attempt:
        submit(result, part="b", day=DAY, year=YEAR, reopen=False)
    return result


example = puzzle.examples[0]

print(apply_func('[/7]', 118))
print(apply_func('[/7]', 16))
log.debug(f'input {example.input_data} expected {example.answer_a}')
assert part_one(example.input_data) == int(example.answer_a)
part_one(puzzle.input_data, attempt=True)

assert part_two(example.input_data) == int(example.answer_b)
part_two(puzzle.input_data, attempt=True)
