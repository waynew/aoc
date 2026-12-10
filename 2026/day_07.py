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
Between = namedtuple("Between", "left,right")
Around = namedtuple("Around", "next,far")
From = namedtuple("From", "other,dist")


class Mark:
    all = {}
    _show_coords = False
    _finding_coords = {}

    def __init__(self, name, relations=None, where=None):
        self.name = name
        self.relations = relations or {}
        self.where = where
        self.wanted_by = set()

    def __repr__(self):
        return f"Mark(name={self.name!r}, relations={self.relations!r}, where={self.where!r})"

    def __str__(self):
        return f"Mark(name={self.name!r}, how={",".join(self.relations)}, where={self.where!r}, wants={self.wants!r})"

    @property
    def wants(self):
        my_wants = set()
        if 'from' in self.relations:
            for fr in self.relations['from']:
                my_wants.add((fr.other.name,))

        if 'between' in self.relations:
            for rel in self.relations['between']:
                my_wants.add((rel.left.name, rel.right.name))

        if 'surrounding' in self.relations:
            for rel in self.relations['surrounding']:
                my_wants.add((rel.next.name, rel.far.name))

        return tuple(sorted(my_wants))

    @classmethod
    def create_all(cls, data):
        cls.all.clear()

        for line in io.StringIO(data):
            bits = line.split()
            name = bits[0]
            mark = cls.all.get(name) or Mark(name=name)
            cls.all[mark.name] = mark
            if "is at" in line:
                x, y = [int(b) for b in bits[-1].split(",")]
                mark.where = mark.relations['at'] = Coord(x=x, y=y)

            elif "between" in line:
                left = cls.all.get(bits[-3]) or Mark(bits[-3])
                right = cls.all.get(bits[-1]) or Mark(bits[-1])
                mark.relations.setdefault('between', set())
                left.relations.setdefault('surrounding', set())
                right.relations.setdefault('surrounding', set())

                cls.all[left.name] = left
                cls.all[right.name] = right
                mark.relations['between'].add(Between(left=left, right=right))
                mark.wanted_by.add(left.name)
                mark.wanted_by.add(right.name)

                left.relations['surrounding'].add(Around(next=mark, far=right))
                right.relations['surrounding'].add(Around(next=mark, far=left))

                left.wanted_by.add(mark.name)
                right.wanted_by.add(mark.name)

            elif "from" in line:
                other = cls.all.get(bits[-1]) or Mark(name=bits[-1])
                mark.relations.setdefault('from', set())
                other.relations.setdefault('from', set())
                cls.all[bits[-1]] = other
                mark.how = "from"
                x, y = [int(b) for b in bits[2].split(",")]
                mark.relations['from'].add(From(other=other, dist=Coord(x, y)))
                other.relations['from'].add(From(other=mark, dist=Coord(-x, -y)))

    @classmethod
    def grow_coords(cls, target=None):
        while any(m.where is None for m in cls.all.values()):
            known = dict()
            has_needs = dict()
            for mark in cls.all.values():
                if mark.where is None:
                    has_needs[mark.name] = mark
                else:
                    known[mark.name] = mark

            ##with open('/tmp/known.txt', 'w') as f:
            #    print('\n'.join(known.keys()), file=f)


            find_count = 0
            for needy in has_needs.values():
                if needs := needy.needed_to_locate(known):
                    if 'from' in needs:
                        other = known[needs[1]]
                        dist = needs[2]
                        log.debug(f"Other: {other.where}")
                        needy.where = Coord(
                                x=other.where.x + dist.x, y=other.where.y + dist.y
                        )
                    elif 'between' in needs:
                        left, right = known[needs[1]], known[needs[2]]
                        dist_x = (right.coords.x - left.coords.x) // 2
                        dist_y = (right.coords.y - left.coords.y) // 2
                        mid_x = left.coords.x + dist_x
                        mid_y = left.coords.y + dist_y
                        needy.where = Coord(x=mid_x, y=mid_y)
                    elif 'surrounding' in needs:
                        next_, far = known[needs[1]], known[needs[2]]
                        dist_x = (far.where.x - next_.where.x)
                        dist_y = (far.where.y - next_.where.y)
                        needy.where = Coord(x = next_.where.x - dist_x, y = next_.where.y-dist_y)
                    else:
                        assert False, f'what? {needs}'
                    log.debug(f'We can find {needy.name} location - {needs}')
                    find_count +=1 
                else:
                    log.debug(f"Cannot find {needy}")


            log.debug(f"We know {len(known)}/{len(cls.all)} values and just found {find_count} more")
            if target is not None and target in known:
                break

#                for from_ in mark.relations.get('from', {}):
#                    if from_.other.name in known:
#
#                for between in mark.relations.get('between', {}):
#                    if not (between.left.where is None or between.right.where is None):
#
#                for surrounding in mark.relations.get('surrounding', {}):
#                    if surrounding.next.name in known and surrounding.far.name in known:
#                        log.debug(f"Surrounded by {surrounding.next!s} and {surrounding.far!s}")



    @classmethod
    def count_unknown(cls):
        return sum(1 for mark in cls.all.values() if mark.where is None)

    def needed_to_locate(self, known):
        if 'from' in self.relations:
            for rel in self.relations['from']:
                if rel.other.name in known:
                    return 'from', rel.other.name, rel.dist

        if 'between' in self.relations:
            for rel in self.relations['between']:
                if rel.left.name in known and rel.right.name in known:
                    return 'between', rel.left.name, rel.right.name

        if 'surrounding' in self.relations:
            for rel in self.relations['surrounding']:
                if rel.next.name in known and rel.far.name in known:
                    return 'surrounding', rel.next.name, rel.far.name


    @property
    def coords(self):
        if self.where is None:
            if 'at' in self.relations:
                self.where = self.relations['at']
            elif 'from' in self.relations:
                for rel in self.relations['from']:
                    # TODO: We hit recursion here. Or it causes a failure -W. Werner, 2026-12-08
                    if rel.other.where:
                        self.where = Coord(
                            x=rel.other.where.x + rel.dist.x, y=rel.other.where.y + rel.dist.y
                        )
                        break
            elif 'between' in self.relations:
                for rel in self.relations['between']:
                    if rel.right.coords and rel.left.coords:
                        dist_x = (rel.right.coords.x - rel.left.coords.x) // 2
                        dist_y = (rel.right.coords.y - rel.left.coords.y) // 2
                        mid_x = rel.left.coords.x + dist_x
                        mid_y = rel.left.coords.y + dist_y
                        self.where = Coord(x=mid_x, y=mid_y)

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

    Mark.grow_coords(target=target)

    mark = Mark.all[target]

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
    #pt = part_two(example.input_data, target="SHOVEL")
    pt = part_two(puzzle.input_data, target="FR")
    pt = part_two(puzzle.input_data, target="QFNRM")
    pt = part_two(puzzle.input_data, target="VVBFFM")
    pt = part_two(puzzle.input_data, target="X")
    print(pt)
    part_two(puzzle.input_data, attempt=True)
