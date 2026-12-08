# /// script
# dependencies = ['advent-of-code-data', 'pudb']
# ///
import io
import logging
import random
import copy
from collections import Counter, defaultdict, namedtuple
from itertools import *

import aocd
from aocd import get_puzzle, submit

DAY = 6
YEAR = 2026

logging.basicConfig(level=logging.DEBUG, filename="/tmp/aoc.log")
log = logging.getLogger(f"day{str(DAY).zfill(2)}")

Corners = namedtuple("Corner", "top_left,top_right,bottom_left,bottom_right")

puzzle = get_puzzle(year=YEAR, day=DAY)


def check_things(data):
    all_connections = defaultdict(set)
    for line in data.splitlines():
        node, _, connections = line.partition("-")
        connections = connections.split(",")
        all_connections[node].update(connections)
        for conn in connections:
            all_connections[conn].add(node)

    c = Counter()
    for conn in list(all_connections)[:10]:
        print(conn, all_connections[conn])
        c[conn] = len(all_connections[conn])

    for conn in c.most_common(10):
        print("Light:", conn)
        print(all_connections[conn])

    print(
        "How many potential corners do we have?",
        sum(1 for c in all_connections if len(all_connections[c]) == 2),
    )

def display_grid(grid):
    return
    for row in grid[::-1]:
        print('\t'.join(r.value for r in row))

def flip_grid(grid):
    new_grid = []
    for y, row in enumerate(grid):
        new_row = [None]*len(grid[0])
        new_grid.append(new_row)
        for x, col in enumerate(row):
            # flip it!
            new_grid[y][x] = grid[x][y]
    return new_grid


def mirror_grid(grid):
    new_grid = []
    for y, row in enumerate(grid):
        new_grid.append(row[::-1])
    return new_grid

def rotate_grid(grid):
    new_grid = list(zip(*grid[::-1]))
    return new_grid


class Light:
    values = {}
    def __init__(self, value, links=None):
        self.links = links or []
        self.value = value

    @classmethod
    def get(cls, value):
        if value in Light.values:
            light = Light.values[value]
        else:
            light = Light(value=value)
            Light.values[value] = light
        return light

    @classmethod
    def lights_from_data(cls, data):
        for line in io.StringIO(data):
            node, _, connections = line.strip().partition("-")
            node = Light.get(node)
            connections = connections.split(",")
            for connection in connections:
                conn = Light.get(connection)
                node.link(conn)

    @classmethod
    def get_corners(cls):
        the_corners = []
        for light in cls.values.values():
            if light.is_corner:
                the_corners.append(light)

        the_corners.sort(key=lambda light: int(light.value))
        return the_corners

    @classmethod
    def clear(cls):
        cls.values.clear()

    @classmethod
    def grid_from_corner(cls, corner):
        top_edge = corner.edges[0]
        row = top_edge
        rows = [row]
        corners_left = {l.value for l in cls.get_corners()}
        top_corners = [l for l in top_edge if l.is_corner]
        bottom_corners = [l for l in cls.get_corners() if l not in top_corners]

        log.debug(f"Top corners {top_corners}")
        log.debug(f"Bottom corners {bottom_corners}")
        log.debug(f"Un-gridded corners {corners_left}")

        while corners_left:
            row = []
            rows.append(row)
            for i, l in enumerate(rows[-2]):
                if l.is_corner:
                    corners_left.remove(l.value)
                lights_already_in_grid = set()
                light_above = rows[-2][i]
                lights_already_in_grid.add(light_above.value)

                if i < len(rows[-2])-1:
                    light_above_right = rows[-2][i+1]

                    lights_already_in_grid.add(light_above_right.value)

                if i > 0:
                    light_above_left = rows[-2][i-1]

                    lights_already_in_grid.add(light_above_left.value)

                if len(rows) > 2:
                    light_above_row_above = rows[-3][i]

                    lights_already_in_grid.add(light_above_row_above.value)
                
                light = [light for light in rows[-2][i].links if light.value not in lights_already_in_grid]
                assert len(light) <= 1, f"Too many lights above {light}, already={lights_already_in_grid}"
                row.extend(light)

        return rows[:-1]

    @classmethod
    def find_middle(cls):
        grid = cls.grid_from_corner(cls.get_corners()[0])
        middle = grid[len(grid)//2][len(grid[0])//2]
        return middle
                         
    def __repr__(self):
        return f"Light(value={self.value!r})"

    def link(self, other):
        if other not in self.links:
            self.links.append(other)
        if not self in other.links:
            other.link(self)

    @property
    def edges(self):
        '''
        Return the edges radiating out from this light. If light is not
        an edge or corner piece, return an empty list.
        '''
        edges = []
        if not (self.is_corner or self.is_side):
            log.debug(f"{self} is not a corner")
            return edges
        else:
            edge_a = [self]
            edge_b = [self]
            edges.append(edge_a)
            edges.append(edge_b)
            start_a, start_b = self.connected_edges
            edge_a.append(start_a)
            edge_b.append(start_b)
            for sides in (edge_a, edge_b):
                edge = sides[1]
                log.debug(f'Gettinng edges from {self.value}')
                here = edge
                next = here.other_side(self)
                log.debug(f'Here {self.value} - next {edge.value} - other side {next}')
                # here = 5
                # next = 7
                # next.other_side(5) = 8
                while not here.is_corner:
                    here, next = next, next.other_side(here)
                    sides.append(here)

        return edges
            
    @property
    def is_corner(self):
        return len(self.links) == 2

    @property
    def is_side(self):
        return len(self.links) == 3

    @property
    def connected_edges(self):
        '''
        edges including corners.
        '''
        links = []
        for link in self.links:
            if link.is_corner or link.is_side:
                links.append(link)
        return links

    def other_side(self, light):
        edges = {l.value: l for l in self.connected_edges}
        log.debug(f'At {self} looing for not {light} in {edges}')
        edges.pop(light.value)
        log.debug(f'other side should be len 1 {edges}')
        return list(edges.values())[0]


def find_corners(graph):
    corners = []
    for node, connections in graph.items():
        if len(connections) == 2:
            corners.append(node)
    assert len(corners) == 4, f"We did not have 4 corners: {corners}"

    log.debug(f"Found corners: {corners}")
    start_from = corners[0]

    return corners


def is_corner(graph, item):
    return len(graph[item]) == 2

def is_side(graph, item):
    return len(graph[item]) == 3


def data_to_graph(data):
    graph = []
    for line in io.StringIO(data):
        node, _, connections = line.strip().partition("-")
        node = Light.get(node)
        connections = connections.split(",")
        for connection in connections:
            conn = Light.get(connection)
            node.link(conn)
    return Light.values


def find_in(grid, value):
    log.debug(f"Looking for {value!r}")
    for x in range(len(grid[0])):
        for y in range(len(grid)):
            if grid[y][x].value == value:
                return (x,y)

    return None

def landmark(grid, shift_to, where_is):
    origin, id = min((v, k) for k,v in shift_to.items())
    log.debug(f"Origin should be {id} - {origin}")

    target = find_in(grid, value=where_is)
    for x in range(len(grid[0])):
        for y in range(len(grid)):
            if grid[y][x].value == id:
                coords = (x,y)
                break

    landmarks = {k: None for k in shift_to.keys()}
    for x in range(len(grid[0])):
        for y in range(len(grid)):
            id =grid[y][x].value
            if id in landmarks:
                landmarks[id] = (x, y)

    translation = (origin[0]-coords[0], origin[1]-coords[1])
    translated = {}
    print(f'landmarks: {landmarks}')
    for id, coord in landmarks.items():
        tgt = shift_to[id]
        actual = (coord[0]+translation[0], coord[1]+translation[1])
        translated[id] = actual
        print(f"\t{id}: {coord} -> {"✓" if actual == tgt else "✗"} act {actual} vs goal {tgt}")

    print(f'\t{where_is}: {target} -> {target[0]+translation[0]}, {target[1]+translation[1]}')

    return landmarks, translated, (target[0]+translation[0],target[1]+translation[1])

def part_one(data, attempt=False):
    Light.clear()
    Light.lights_from_data(data)
    result = int(Light.find_middle().value)
    if attempt:
        submit(result, part="a", day=DAY, year=YEAR, reopen=False)
    return result


def part_two(data, attempt=False, coords_for='7', shift_to={'1': (42,30), '2': (29,59), '3': (56,35)}):
    Light.clear()
    Light.lights_from_data(data)
    corners = Light.get_corners()
    grid = Light.grid_from_corner(corners[3])

    result = None
    ops = [
        mirror_grid,

        mirror_grid,
        flip_grid,

        flip_grid,
        mirror_grid,

        rotate_grid,
        flip_grid,
        mirror_grid

    ]
    for op in ops:
        grid = op(grid)
        lm, coords, target = landmark(grid, shift_to, where_is=coords_for)
        if coords == shift_to:
            result = ','.join(str(s) for s in target)
            break
    else:
        print("nope")


    print('my grid')
    display_grid(grid)

    grid = flip_grid(grid)
    print('my flippin grid')
    display_grid(grid)
    lm, coords, target = landmark(grid, shift_to, where_is=coords_for)
    if coords == shift_to:
        result = ','.join(str(s) for s in target)

    grid = mirror_grid(grid)
    print('my mirrored drig')
    display_grid(grid)
    lm, coords, target = landmark(grid, shift_to, where_is=coords_for)
    if coords == shift_to:
        result = ','.join(str(s) for s in target)

    grid = flip_grid(grid)
    print('my flipped mirrored drig')
    display_grid(grid)
    lm, coords, target = landmark(grid, shift_to, where_is=coords_for)
    print(coords, shift_to)
    if coords == shift_to:
        result = ','.join(str(s) for s in target)

    grid = mirror_grid(grid)
    print('my mirrored drig')
    display_grid(grid)
    lm, coords, target = landmark(grid, shift_to, where_is=coords_for)
    if coords == shift_to:
        result = ','.join(str(s) for s in target)

    grid = flip_grid(grid)
    print('my flipped mirrored drig')
    display_grid(grid)
    lm, coords, target = landmark(grid, shift_to, where_is=coords_for)
    print(coords, shift_to)
    if coords == shift_to:
        result = ','.join(str(s) for s in target)

    grid = flip_grid(grid)
    print('my flipped mirrored drig')
    display_grid(grid)
    lm, coords, target = landmark(grid, shift_to, where_is=coords_for)
    print(coords, shift_to)
    if coords == shift_to:
        result = ','.join(str(s) for s in target)

    grid = rotate_grid(grid)
    print("Next!")
    display_grid(grid)
    lm, coords, target = landmark(grid, shift_to, where_is=coords_for)
    print(coords, shift_to)
    if coords == shift_to:
        result = ','.join(str(s) for s in target)

    print(f"Result: {result}")
    if attempt:
        submit(result, part="b", day=DAY, year=YEAR, reopen=False)
    return result


example = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip()

Light.lights_from_data(puzzle.input_data)
corners = Light.get_corners()
print(Light.get_corners())
for row in Light.grid_from_corner(corners[0]):
    print(row)
Light.clear()

print('='*50)

Light.lights_from_data(example)
corners = Light.get_corners()
print(corners)
print(corners[0].edges)
print('Grid:')
grid = Light.grid_from_corner(corners[0])
for row in grid:
    print(row)

middle = grid[len(grid)//2][len(grid[0])//2]
print('mid', middle)

#graph = data_to_graph(example)
#map_ = graph_to_map(graph)
#print(map_)
#corners = find_corners(graph)
#print(graph)

example = puzzle.examples[0]

#check_things(puzzle.input_data)

if not puzzle.answered_a:
    assert part_one(example.input_data) == int(example.answer_a)
    part_one(puzzle.input_data, attempt=True)

if not puzzle.answered_b:
    assert part_two(str(example.input_data),shift_to={'1': (11,20), '2': (10,22), '3': (12,20)}) == "12,22", f"{example.answer_b}"
    print()
    print()
    part_two(puzzle.input_data, coords_for='2026', attempt=True)
