# /// script
# dependencies = ['advent-of-code-data', 'pudb']
# ///
import io
import logging
from collections import Counter, namedtuple, defaultdict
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
    def old_wants(self):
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

    @property
    def wants(self):
        my_wants = set()
        if 'from' in self.relations:
            for fr in self.relations['from']:
                my_wants.add(fr.other.name)

        if 'between' in self.relations:
            for rel in self.relations['between']:
                my_wants.add(rel.left.name)
                my_wants.add(rel.right.name)

        if 'surrounding' in self.relations:
            for rel in self.relations['surrounding']:
                my_wants.add(rel.next.name)
                my_wants.add(rel.far.name)

        return my_wants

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
        last_attempt = None
        for i in range(1,12):
            wanted_by = defaultdict(set)
            known = dict()
            has_needs = dict()
            for mark in cls.all.values():
                if mark.where is None:
                    has_needs[mark.name] = mark
                    for want in mark.wants:
                        wanted_by[want].add(mark.name)
                else:
                    known[mark.name] = mark


            print(f'pass {i}, we know', len(known))
            for mark in cls.all.values():
                if mark.where is not None:
                    needs = wanted_by.get(mark.name, set()).copy()
                    #log.debug(mark.name, 'is wanted by', len(needs))
                    for need in needs:
                        needy = cls.all[need]
                        if needy.where_from(mark):
                            log.debug(f"{needy} needs have been met")
                            wanted_by[mark.name].remove(needy.name)

                        if needy.between_has(mark):
                            log.debug(f"{needy} between needs have been met")
                            wanted_by[mark.name].remove(needy.name)

                        if needy.surrounding(mark):
                            log.debug(f"{needy} between needs have been met")
                            wanted_by[mark.name].remove(needy.name)

            if last_attempt == len(known):
                #needy.traverse()
                break
            last_attempt = len(known)
        return cls.fml()

    @classmethod
    def fml(cls):
        coords = [v.where for v in cls.all.values() if v.where is not None]
        by_x = defaultdict(list)
        by_y = defaultdict(list)

        for coord in coords:
            by_x[coord.x].append(coord)
            by_y[coord.y].append(coord)


        cx = Counter(c.x for c in coords)
        cy = Counter(c.y for c in coords)
        print(cx.most_common())
        print(cy.most_common())

        print()
        print(by_y[11672])
        print()
        print(by_y[17096])

        exit
        return
        cols = max(v.where.x for v in cls.all.values() if v.where is not None)+1
        rows = max(v.where.y for v in cls.all.values() if v.where is not None)+1

        grid = [[' ']*cols for _ in range(rows)]

        for where in (v.where for v in cls.all.values() if v.where is not None):
            try:
                grid[where.y][where.x] = '1'
            except IndexError:
                breakpoint()

        smollest = min(v.where for v in cls.all.values() if v.where is not None)
        lorgest = max(v.where for v in cls.all.values() if v.where is not None)

        distance = lorgest.x - smollest.x, lorgest.y - smollest.y
        print(distance)
        print(distance[0]/distance[1])

        with open('/tmp/out.txt', 'w') as f:
            for row in grid:
                print(''.join(row), file=f)
        exit()
        return
        origin = next(iter(v for v in cls.all.values() if v.where is not None)).where
        top_left = top_right = bottom_right = origin

        for val in cls.all.values():
            if val.where is None:
                continue

            if val.where < origin:
                origin = val.where

            if val.where.x <= top_left.x and val.where.y > top_left.y:
                top_left = val.where


            if val.where.y >= top_right.y and val.where.x >= top_right.x:
                top_right = val.where

            if val.where.y < bottom_right.y and val.where.x >= bottom_right.x:
                bottom_right = val.where

        d = (bottom_right.y - top_left.y) * (top_right.x - origin.x) - (bottom_right.x - top_left.x) * (top_right.y - origin.y)
        if d:
            uA = ((bottom_right.x - top_left.x) * (origin.y - top_left.y) - (bottom_right.y - top_left.y) * (origin.x - top_left.x)) / d
            uB = ((top_right.x - origin.x) * (origin.y - top_left.y) - (top_right.y - origin.y) * (origin.x - top_left.x)) / d
        else:
            return
        if not(0 <= uA <= 1 and 0 <= uB <= 1):
            return
        x = origin.x + uA * (top_right.x - origin.x)
        y = origin.y + uA * (top_right.y - origin.y)

        print(x,y)
        return int(x),int(y)
        



    @classmethod
    def count_unknown(cls):
        return sum(1 for mark in cls.all.values() if mark.where is None)

    def traverse(self, level=0, seen=None):
        seen = seen or set()
        if self.name in seen:
            if self.where is None:
                print(f"{' '*level}{self.name} has already been seen with no known locations")
            else:
                print(f"{' '*level}{self.name} has already been seen at {self.where}")
            return
        
        seen.add(self.name)
        if self.where is None:
            print(f"{' '*level}{self.name} has no known location")
        else:
            print(f"{' '*level}{self.name} is at {self.where}")
            return

        for kind in self.relations:
            print(f" {' '*level}{kind}")
            match kind:
                case 'from':
                    for rel in self.relations['from']:
                        print(f"  {' '*level}other")
                        rel.other.traverse(level=level+2, seen=seen)
                case 'between':
                    for rel in self.relations['between']:
                        print(f"  {' '*level}R")
                        rel.left.traverse(level=level+2, seen=seen)
                        print(f"  {' '*level}L")
                        rel.right.traverse(level=level+2, seen=seen)
                case 'surrounding':
                    for rel in self.relations['surrounding']:
                        print(f"  {' '*level}N")
                        rel.next.traverse(level=level+2, seen=seen)
                        print(f"  {' '*level}F")
                        rel.far.traverse(level=level+2, seen=seen)
                case _:
                    assert False


    def where_from(self, other):
        if 'from' in self.relations:
            for r in self.relations['from']:
                if r.other.name == other.name:
                    dist = r.dist
                    break
            else:
                return None

            if other.where:
                self.where = Coord(
                    x=other.where.x + dist.x, y=other.where.y + dist.y
                )
                return self.where
        return None

    def between_has(self, other):
        if 'between' in self.relations:
            rel = None
            for btw in self.relations['between']:
                if btw.left.name == other.name or btw.right.name == other.name:
                    rel = btw
                    break
            else:
                return None

            if rel.left.where and rel.right.where:
                dist_x = (rel.right.coords.x - rel.left.coords.x) // 2
                dist_y = (rel.right.coords.y - rel.left.coords.y) // 2
                mid_x = rel.left.coords.x + dist_x
                mid_y = rel.left.coords.y + dist_y
                self.where = Coord(x=mid_x, y=mid_y)
                return self.where
        return None

    def surrounding(self, other):
        if 'surrounding' in self.relations:
            for rel in self.relations['surrounding']:
                if rel.next.name == other.name or rel.far.name == other.name:
                    break
            else:
                return None

            if rel.next.where is None or rel.far.where is None:
                return None

            dist_x = rel.next.where.x - rel.far.where.x
            dist_y = rel.next.where.y - rel.far.where.y

            self.where = Coord(x=rel.next.where.x-dist_x, y=rel.next.where.y)
            return self.where

        return None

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

    result = ','.join(str(s) for s in Mark.grow_coords(target=target))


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
