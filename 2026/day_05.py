# /// script
# dependencies = ['advent-of-code-data']
# ///
import io
import logging
from collections import Counter, namedtuple
from functools import lru_cache
from itertools import *

from aocd import get_puzzle, submit

logging.basicConfig(level=logging.DEBUG, filename="/tmp/aoc.log")
log = logging.getLogger("day05")

DAY = 5
YEAR = 2026

puzzle = get_puzzle(year=YEAR, day=DAY)
log.debug(f"Got puzzle input weith {len(puzzle.examples)} examples")


def apply_func(button, value):
    match button:
        case "[bksp]":
            return value // 10
        case "[oct]":
            return int(oct(value)[2:])
        case btn if btn.startswith("[*"):
            a = int(btn[2:-1])
            return value * a
        case btn if btn.startswith("[/"):
            a = int(btn[2:-1])
            return value // a
        case btn if "->" in btn:
            a, _, b = btn.partition("->")
            a = a[1:]
            b = b[:-1]
            return int(str(value).replace(a, b))
        case _:
            a = int(button[1:-1])
            return value * 10 + a


def possible_states(buttons, state=0, presses_left=0):
    states = set()
    states.add((None, state))
    for press in range(presses_left):
        log.debug(f"States: {states}")
        to_add = set()
        for button in buttons:
            to_add.update((button, apply_func(button, state[1])) for state in states)
        states.update(to_add)
    return set(state[1] for state in states)


def possible_states_with_limit(buttons, state=0, digit_limit=4):
    states = set()
    states.add(0)
    changed = True
    while changed:
        log.debug(f"States: {states}")
        to_add = set()
        for button in buttons:
            to_add.update(apply_func(button, state) for state in states)
        changed = False
        for change in to_add.difference(states):
            if len(str(change)) <= 4:
                changed = True
                states.add(change)
    return states


def part_one(data, attempt=False):
    states = possible_states(buttons=tuple(data.strip().split()), presses_left=3)
    log.debug(f"States: {states}")
    for state in sorted(states):
        log.debug(f"\t{state}")
    result = sum(states)
    if attempt:
        submit(result, part="a", day=DAY, year=YEAR, reopen=False)
    return result


def part_two(data, attempt=False):
    log.debug("Part two")
    states = possible_states_with_limit(buttons=tuple(data.strip().split()))
    log.debug(f"States: {states}")
    for state in sorted(states):
        log.debug(f"\t{state}")
    result = sum(states)
    log.debug(f"Result {result}")
    if attempt:
        submit(result, part="b", day=DAY, year=YEAR, reopen=False)
    return result


example = puzzle.examples[0]

print(apply_func("[/7]", 118))
print(apply_func("[/7]", 16))
p1 = part_one(example.input_data)
log.debug(f"input {example.input_data} expected {example.answer_a} - was {p1}")
assert p1 == int(example.answer_a)
part_one(puzzle.input_data, attempt=True)

assert part_two(example.input_data) == int(example.answer_b)
part_two(puzzle.input_data, attempt=True)
