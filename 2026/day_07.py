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

Coord = namedtuple("Coord", "x,y")


class Mark:
    all = {}
    _show_coords = False
    _finding_coords = set()

    def __init__(self, name, how, relations=None, where=None):
        self.name = name
        self.how = how
        self.relations = relations
        self.where = where

    def __repr__(self):
        return f"Mark(name={self.name!r}, how={self.how!r}, relations={self.relations!r}, where={self.where!r})"

    def __str__(self):
        return f"Mark(name={self.name!r}, how={self.how!r})"

    @classmethod
    def create_all(cls, data):
        cls.all.clear()

        for line in io.StringIO(data):
            bits = line.split()
            name = bits[0]
            mark = cls.all.get(name) or Mark(name=name, how=None)
            cls.all[mark.name] = mark
            if "is at" in line:
                x, y = [int(b) for b in bits[-1].split(",")]
                mark.how = "known"
                mark.where = Coord(x=x, y=y)
            elif "between" in line:
                left = cls.all.get(bits[-3]) or Mark(bits[-3], how=None)
                right = cls.all.get(bits[-1]) or Mark(bits[-1], how=None)
                cls.all[left.name] = left
                cls.all[right.name] = right
                mark.how = "between"
                mark.relations = {"left": left, "right": right}

                if left.how is None:
                    left.how = "surrounding"
                    left.relations = {"next": mark, "far": right}

                if right.how is None:
                    right.how = "surrounding"
                    right.relations = {"next": mark, "far": left}
            elif "from" in line:
                other = cls.all.get(bits[-1]) or Mark(name=bits[-1], how=None)
                cls.all[bits[-1]] = other
                mark.how = "from"
                x, y = [int(b) for b in bits[2].split(",")]
                mark.relations = {"other": other, "dist": Coord(x, y)}

                if other.how is None:
                    other.how = "from"
                    other.relations = {"other": mark, "dist": Coord(-x, -y)}

    @classmethod
    def fill_out_coords(cls):
        prev_count = -1
        decreasing = True
        pass_num = 0
        known = set()
        while decreasing:
            pass_num += 1
            missing = set()
            for mark in cls.all.values():
                if mark.how == 'known':
                    mark.coords
                    known.add(mark.name)
                elif mark.how == 'from' and mark.relations['other'].where is not None:
                    mark.coords
                    known.add(mark.name)
                elif mark.how == 'between':
                    if mark.relations['left'].where is not None and mark.relations['right'].where is not None:
                        mark.coords
                        known.add(mark.name)
                    else:
                        missing.add(mark.name)
                elif mark.how == 'surrounding':
                    if mark.relations['next'].where is not None and mark.relations['far'].where is not None:
                        known.add(mark.name)
                        mark.coords
                    else:
                        missing.add(mark.name)
            decreasing = len(missing) < prev_count or prev_count < 0 
            prev_count = len(missing)
            print(f"Pass {pass_num} count: {len(missing)}")

        log.debug(f'Not found: \n\t{"\n\t".join(missing)}')
        with open('/tmp/missing.txt', 'w') as f:
            f.write('\n'.join(missing))

        with open('/tmp/known.txt', 'w') as f:
            f.write('\n'.join(known))


    @property
    def coords(self):
        if self.name == "VVBFFM":
            print(self.relations['left'].name, self.relations['right'].name)
        if self.name in Mark._finding_coords:
            return self.where

        Mark._finding_coords.add(self.name)
        if self.where is None:
            match self.how:
                case "known":
                    coord = self.location
                case "from":
                    dist = self.relations["dist"]
                    other = self.relations["other"]
                    self.where = Coord(
                        x=other.coords.x + dist.x, y=other.coords.y + dist.y
                    )
                case "between":
                    left = self.relations["left"]
                    right = self.relations["right"]
                    dist_x = (right.coords.x - left.coords.x) // 2
                    dist_y = (right.coords.y - left.coords.y) // 2
                    mid_x = left.coords.x + dist_x
                    mid_y = left.coords.y + dist_y
                    self.where = Coord(x=mid_x, y=mid_y)
                case _:
                    coord = None

        Mark._finding_coords.remove(self.name)
        return self.where


def part_one(data, attempt=False, target="SHOVEL"):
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
            steps.setdefault(bits[-3], {"surrounding": bits[0], "other": bits[-1]})
            steps.setdefault(bits[-1], {"surrounding": bits[0], "other": bits[-3]})
        elif "from" in line:
            x, y = [int(b) for b in bits[2].split(",")]
            steps[bits[0]] = {"from": bits[-1], "dist": (x, y)}
            if bits[-1] not in steps:
                steps[bits[-1]] = {"from": bits[0], "dist": (-1 * x, -1 * y)}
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
                    source = steps[location]["from"]
                    dist = steps[location]["dist"]
                    if source in locations and locations[source] is not None:
                        source_xy = locations[source]
                        locations[location] = (
                            source_xy[0] + dist[0],
                            source_xy[1] + dist[1],
                        )
                elif "between" in steps[location]:
                    source = steps[location]
                    a, b = source["between"]
                    if (
                        a in locations
                        and locations[a] is not None
                        and b in locations
                        and locations[b] is not None
                    ):
                        loc_a = locations[a]
                        loc_b = locations[b]

                        x = loc_a[0] - (loc_a[0] - loc_b[0]) // 2
                        y = loc_a[1] - (loc_a[1] - loc_b[1]) // 2
                        locations[location] = (x, y)
                elif "surrounding" in steps[location]:
                    this = location
                    that = steps[location]["other"]
                    middle = steps[location]["surrounding"]
                    if locations.get(middle) and locations.get(that):
                        distance = (
                            locations[middle][0] - locations[that][0],
                            locations[middle][1] - locations[that][1],
                        )
                        locations[location] = (
                            locations[middle][0] + distance[0],
                            locations[middle][1] + distance[1],
                        )

        log.debug(f"Missing count: {len(missing)}")
        if last_missing == missing:
            breakpoint()

    log.debug(f"Locations: {locations}")

    result = ",".join(str(s) for s in locations["SHOVEL"])
    log.debug(f"Result: {result}")
    if attempt:
        submit(result, part="a", day=DAY, year=YEAR, reopen=False)
    return result


def part_two(data, attempt=False, target="X"):
    Mark.create_all(data=data)

    Mark.fill_out_coords()

    mark = Mark.all[target]
    print(mark.coords)
    result = ",".join(str(s) for s in mark.coords)


    if attempt:
        submit(result, part="b", day=DAY, year=YEAR, reopen=False)
    return result


example = puzzle.examples[0]

log.debug("hey")
if not puzzle.answered_a:
    assert part_one(example.input_data) == example.answer_a, f"{example.answer_a}"
    part_one(puzzle.input_data, attempt=True)

if not puzzle.answered_b:
    #print(example.input_data)
    #pt = part_two(example.input_data, target="SHOVEL")
    #assert pt == example.answer_a, f"{pt} - {example.answer_a}"
    #VVBFFM - QFNRM:FR
    pt = part_two(puzzle.input_data, target="FR")
    pt = part_two(puzzle.input_data, target="QFNRM")
    pt = part_two(puzzle.input_data, target="VVBFFM")
    print(pt)
    part_two(puzzle.input_data, attempt=True)
