# /// script
# dependencies = ['advent-of-code-data', 'pudb']
# ///
import io
import logging
from collections import Counter, namedtuple
from itertools import *

from aocd import get_puzzle, submit

logging.basicConfig(level=logging.DEBUG, filename="/tmp/aoc.log")

DAY = 8
YEAR = 2026
log = logging.getLogger(f"day{DAY:02}")

puzzle = get_puzzle(year=YEAR, day=DAY)


def make_pw_string(seed, start, length):
    length_needed = start + length
    pw_string = list(seed)
    step = 1
    while len(pw_string) <= length_needed:
        to_append = pw_string[step - 1 : (step) * 2 - 1]
        # log.debug(f'Appending {to_append}')
        pw_string.extend(to_append[::-1])
        # log.debug(''.join(pw_string))
        step += 1

    return "".join(pw_string[start - 1 : start - 1 + length])


def find_ludicrous_seed(seed, length=100000000000000):
    strlen = 1
    pw_string = list(seed)
    fake_length = len(pw_string)
    while fake_length < length:
        log.debug(f"{strlen} - {''.join(pw_string)}")
        to_append = pw_string[:strlen*2-1]
        pw_string.extend(to_append[::-1])
        pw_string = pw_string[strlen-1:]
        fake_length += strlen
        strlen += 1

        input()
    return "".join(pw_string)

def part_one(data, attempt=False):
    data = data.splitlines()
    seed = data[0].split()[-1]
    password_start = int(data[1].split()[-1])
    password_length = int(data[2].split()[-1])
    pw_string = make_pw_string(seed=seed, start=password_start, length=password_length)
    log.debug(f"pw_string {pw_string}")

    result = pw_string
    if attempt:
        submit(result, part="a", day=DAY, year=YEAR, reopen=False)
    return result


def part_two(data, attempt=False):
    data = data.splitlines()
    seed = data[0].split()[-1]
    password_start = int(data[1].split()[-1])
    password_length = int(data[2].split()[-1])

    seed = find_ludicrous_seed(seed)


    exit()
    pw_string = make_pw_string(
        seed=seed, start=password_start + 100000000000000, length=password_length
    )
    log.debug(f"pw_string {pw_string}")

    result = pw_string
    if attempt:
        submit(result, part="b", day=DAY, year=YEAR, reopen=False)
    return result


example = puzzle.examples[0]

if not puzzle.answered_a:
    assert part_one(example.input_data) == example.answer_a
    part_one(puzzle.input_data, attempt=True)

if not puzzle.answered_b:
    assert part_two(example.input_data) == int(example.answer_b)
    part_two(puzzle.input_data, attempt=True)
