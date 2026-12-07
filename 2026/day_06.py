# /// script
# dependencies = ['advent-of-code-data']
# ///
import io
import logging
import random
import copy
from collections import Counter, defaultdict, namedtuple
from itertools import *

from aocd import get_puzzle, submit

logging.basicConfig(level=logging.DEBUG, filename="/tmp/aoc.log")
log = logging.getLogger("dayXX")

DAY = 6
YEAR = 2026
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


def graph_to_map(graph):
    corners = find_corners(graph)
    graph = {k: list(v) for k,v in graph.items()}
    seen = set()
    here = random.choice(corners)
    here = '4'
    rows = []
    row = []

    prev = None
    row_i = 0
    for pass_ in (0, 1):
        seen.add(here)
        row.append(here)
        next_light = graph[here][0]


        if is_corner(next_light):
            rows.append(row)
            print('le rows', rows)
            row = []

        print(rows)


def data_to_graph(data):
    graph = defaultdict(set)
    for line in io.StringIO(data):
        node, _, connections = line.strip().partition("-")
        connections = connections.split(",")
        graph[node].update(connections)
        for conn in connections:
            graph[conn].add(node)
    return graph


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


example = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip()

graph = data_to_graph(example)
map_ = graph_to_map(graph)
print(map_)
#corners = find_corners(graph)
print(graph)

exit()
example = puzzle.examples[0]

check_things(puzzle.input_data)

assert part_one(example.input_data) == int(example.answer_a)
part_one(puzzle.input_data, attempt=True)

assert part_two(example.input_data) == int(example.answer_b)
part_two(puzzle.input_data, attempt=True)
