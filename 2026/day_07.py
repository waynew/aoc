# /// script
# dependencies = ['advent-of-code-data', 'pudb']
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


def part_one(data, attempt=False, target='SHOVEL'):
    steps = {}
    locations = {}

    for line in io.StringIO(data):
        bits = line.split()
        locations[bits[0]] = None
        if "is at" in line:
            x, y = [int(b) for b in bits[-1].split(",")]
            steps[bits[0]] = {"at": (x, y)}
            locations[bits[0]] = (x, y)
        elif "between" in line:
            steps[bits[0]] = {"between": (bits[-3], bits[-1])}
            locations.setdefault(bits[-3], None)
            locations.setdefault(bits[-1], None)
            steps.setdefault(bits[-3], {"surrounding": bits[0], 'other': bits[-1]})
            steps.setdefault(bits[-1], {"surrounding": bits[0], 'other': bits[-3]})
        elif "from" in line:
            x, y = [int(b) for b in bits[2].split(",")]
            steps[bits[0]] = {"from": bits[-1], "dist": (x, y)}
            if bits[-1] not in steps:
                steps[bits[-1]] = {"from": bits[0], "dist": (-1*x, -1*y)}
                locations.setdefault(bits[-1], None)

    log.debug(f"Steps {steps}")
    missing = set()
    while locations[target] is None:
        last_missing = missing
        missing = set()
        for location, coords in locations.items():
            if coords is None:
                missing.add(location)
                log.debug(f"Location {location}: {coords}")
                if "from" in steps[location]:
                    source = steps[location]['from']
                    dist = steps[location]['dist']
                    if source in locations and locations[source] is not None:
                        source_xy = locations[source]
                        locations[location] = (source_xy[0]+dist[0], source_xy[1]+dist[1])
                elif 'between' in steps[location]:
                    source = steps[location]
                    a,b = source['between']
                    if a in locations and locations[a] is not None and b in locations and locations[b] is not None:
                        loc_a = locations[a]
                        loc_b = locations[b]

                        x = loc_a[0]-(loc_a[0]-loc_b[0])//2
                        y = loc_a[1]-(loc_a[1]-loc_b[1])//2
                        locations[location] = (x,y)
                elif 'surrounding' in steps[location]:
                    this = location
                    that = steps[location]['other']
                    middle = steps[location]['surrounding']
                    if locations.get(middle) and locations.get(that):
                        distance = (locations[middle][0]-locations[that][0],
                                    locations[middle][1]-locations[that][1])
                        locations[location] = (locations[middle][0]+distance[0], locations[middle][1]+distance[1])


        log.debug(f"Missing count: {len(missing)}")
        if last_missing == missing:
            breakpoint()

    log.debug(f'Locations: {locations}')

    result = ','.join(str(s) for s in locations['SHOVEL'])
    log.debug(f'Result: {result}')
    if attempt:
        submit(result, part="a", day=DAY, year=YEAR, reopen=False)
    return result


def part_two(data, attempt=False):
    result = part_one(data, target='X')
    if attempt:
        submit(result, part="b", day=DAY, year=YEAR, reopen=False)
    return result


example = puzzle.examples[0]

log.debug("hey")
if not puzzle.answered_a:
    assert part_one(example.input_data) == example.answer_a, f"{example.answer_a}"
    part_one(puzzle.input_data, attempt=True)

if not puzzle.answered_b:
    part_two(puzzle.input_data, attempt=True)
