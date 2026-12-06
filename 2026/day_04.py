# /// script
# dependencies = ['advent-of-code-data']
# ///
import io
import logging
import math
from collections import *
from itertools import *

from aocd import get_puzzle, submit

logging.basicConfig(level=logging.DEBUG, filename="/tmp/aoc.log")
log = logging.getLogger("day04")

DAY = 4
YEAR = 2026

log.debug("getting puzzle")
puzzle = get_puzzle(year=YEAR, day=DAY)
log.debug("puzzle data got")


def check_pattern(pattern, target):
    """
    Return `True` if pattern matches the target, ignoring any `?` in the
    target.
    """
    for longest, (this, that) in enumerate(zip(cycle(pattern), target)):
        if that == "?":
            continue
        elif this != that:
            log.debug(f"Longest match: {longest}/{len(target)}")
            return False
    return True


def first_mismatch(pattern, target):
    """
    Compare `pattern` to `target` and return the index and char of the first
    mismatched letter. Return None if the pattern matches the target.
    """
    for longest, (this, that) in enumerate(zip(cycle(pattern), target)):
        if that == "?":
            continue
        elif this != that:
            return longest, that
    return None


def up_to_mismatch(pattern, target):
    good_pat = []
    good_target = []
    mismatches = []
    bonk_pat = []
    bonk_floop = []
    for longest, (this, that) in enumerate(zip(cycle(pattern), target)):
        good_pat.append(this)
        good_target.append(that)
        if that == "?" or this == "?" or this == that:
            mismatches.append(" ")
            bonk_pat.append(" ")
            bonk_floop.append(" ")
        elif this != that:
            mismatches.append("V")
            bonk_pat.append(this)
            bonk_floop.append(that)
    return (
        "".join(bonk_pat),
        "".join(bonk_floop),
        "".join(mismatches),
        "".join(good_pat),
        "".join(good_target),
    )


def find_shortest_pattern(barcode):
    unique_letters = set(barcode.replace("?", ""))
    log.debug(f"Unique letters: {unique_letters}")
    if not unique_letters:
        return "r"
    elif len(unique_letters) == 1:
        return unique_letters.pop()
    else:
        minimum_pattern = max((len(sub), sub) for sub in barcode.split("?"))
        log.debug(f"Smallest pattern {minimum_pattern}")
        if len(minimum_pattern) <= len(unique_letters):
            log.debug("Pattern should be found in permutations of unique letters")

        for option in permutations(unique_letters):
            pattern = "".join(option)
            if check_pattern(pattern, barcode):
                return pattern

        extra_count = 0
        extras_to_use = list(unique_letters)
        while extra_count + len(unique_letters) <= len(barcode):
            extra_count += 1
            for combo in product(unique_letters, repeat=extra_count):
                letters = "".join(unique_letters) + "".join(combo)
                log.debug(f"Trying {letters}")
                for option in permutations(letters):
                    pattern = "".join(option)
                    if check_pattern(pattern, barcode):
                        return pattern
            log.debug(f"Count: {extra_count + len(unique_letters)} - {len(barcode)}")

        return barcode


def search_shortest_pattern(barcode):
    minimum_pattern = max((len(sub), sub) for sub in barcode.split("?"))
    log.debug(f"Min pattern {minimum_pattern}")
    if barcode[0] != "?":
        pattern = list(barcode[: barcode.find("?")])
    else:
        pattern = []

    loop_times = 0
    while mismatch := first_mismatch(pattern, barcode):
        loop_times += 1
        pattern += ["?"] * (mismatch[0] - len(pattern))
        pattern.append(mismatch[1])
        print("\n".join(up_to_mismatch(pattern, barcode)))
        print()
        if loop_times > 4:
            break

    log.debug(f"Pattern {pattern}")
    return "".join(pattern)


def break_pattern(part, barcode):
    if check_pattern(part, barcode):
        return part


def part_one(data, attempt=False):
    log.debug(f"Data: {data}")
    lines = io.StringIO(data.strip())
    instructions = []
    f = open("/tmp/questions.txt", "w")
    for line in lines:
        line = line.strip()
        pattern = find_shortest_pattern(barcode=line)
        instructions.append(pattern)
        if len(pattern) > 3:
            print(line, pattern, file=f)
        log.debug(f"line: {line!r} {pattern}")
    f.close()
    result = sum(len(i) for i in instructions)
    if attempt:
        submit(result, part="a", day=DAY, year=YEAR, reopen=False)
    return result


def blarp(data):
    barcode = data
    minimum_pattern = max((len(sub), sub) for sub in barcode.split("?"))
    pattern = minimum_pattern[1]
    required_letters = set(barcode.replace("?", ""))
    # print(required_letters)

    for i in range(len(minimum_pattern), len(barcode)):
        d = up_to_mismatch(barcode[:i], barcode)
        log.debug(f"le {i}")
        if not ("V") in d[2]:
            break
    print(i)
    print("\n".join(d))

    return i


def part_two(data, attempt=False):
    data = "".join(data.split("\n"))
    result = blarp(data)
    if attempt:
        submit(result, part="b", day=DAY, year=YEAR, reopen=False)
    return result


example = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

if False:
    res = part_one(example)
    log.debug(f"Part one result: {res}")
    assert res == 16

    example = puzzle.examples[0]

    assert part_one(example.input_data) == int(example.answer_a)
    log.info("Sweet! We passed example! Trying with real data...")
    print(part_one(puzzle.input_data, attempt=True))

example = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""
assert part_two(example) == 16
part_two(puzzle.input_data, attempt=True)
