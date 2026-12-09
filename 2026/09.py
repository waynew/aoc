# /// script
# dependencies = ['advent-of-code-data', 'pudb']
# ///
import io
import copy
import logging
from collections import Counter, namedtuple
from itertools import *

from aocd import get_puzzle, submit

logging.basicConfig(level=logging.DEBUG, filename="/tmp/aoc.log")

DAY = 9
YEAR = 2026
log = logging.getLogger(f"day{DAY:02}")

puzzle = get_puzzle(year=YEAR, day=DAY)

PRINT_TIME_MICROSECONDS = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
        '.': 0,
        '#': 0,
}

DIR_TO_VALUE = {
    'U': '|',
    'D': '|',
    'DU': '|',
    'L': '-',
    'R': '-',
    'LR': '-',
    'LU': 'J',
    'RU': 'L',
    'DL': '7',
    'DR': 'F',
}

def grid_microseconds(grid):
    total_microseconds = 0
    for i, row in enumerate(grid):
        row_factor = i
        for j, col in enumerate(row):
            col_factor = 1000*j
            μs = PRINT_TIME_MICROSECONDS[col] * (1 + row_factor + col_factor)
            total_microseconds += μs
    return total_microseconds


def data_to_grid(data):
    grid = []
    for line in io.StringIO(data):
        grid.append(list(line.strip()))
    return grid


def display_grid(grid):
    print('\n')
    for row in grid:
        print(''.join(row))
    print('\n')


def surrounding(row,col,grid):
    around = {'above': None, 'below': None, 'left': None, 'right': None}
    if row > 0:
        around['above'] = grid[row-1][col]

    if row < len(grid)-1:
        around['below'] = grid[row+1][col]

    if col > 0:
        around['left'] = grid[row][col-1]

    if col < len(grid[row])-1:
        around['right'] = grid[row][col+1]

    return around


def connectable_directions(around):
    dirs = []
    any_dir = set('.')
    from_below = set('|F7')
    from_above = set('|JL')
    from_left = set('-7J')
    from_right = set('-FL')

    if around['above'] in from_below:
        if around['below'] in from_above:
            return 'DU'
        elif around['left'] in from_right:
            return 'DL'
        elif around['right'] in from_left:
            return 'DR'
    elif around['below'] in from_above:
        if around['above'] in from_below:
            return 'DU'
        elif around['left'] in from_right:
            return 'DL'
        elif around['right'] in from_left:
            return 'DR'
    elif around['left'] in from_right:
        if around['right'] in from_left:
            return 'LR'


    if around['above'] in any_dir.union(from_below):
        dirs.append('U')

    if around['below'] in any_dir.union(from_above):
        dirs.append('D')

    if around['left'] in any_dir.union(from_right):
        dirs.append('L')

    if around['right'] in any_dir.union(from_left):
        dirs.append('R')

    return ''.join(sorted(dirs))


def around_to_value(around):
    if around['above'] == '.' == around['below']:
        return '|'
    elif around['left'] == '.' == around['right']:
        return '-'
    elif around['below'] == '.' == around['right']:
        return 'F'
    elif around['below'] == '.' == around['left']:
        return '7'
    elif around['above'] == '.' == around['right']:
        return 'L'
    elif around['above'] == '.' == around['left']:
        return 'J'
    assert False, f"WTF {around}"


def fill_grid(grid):
    grid = copy.deepcopy(grid)
    log.debug(f'Current corners: {grid[0][0]}, {grid[0][-1]}, {grid[-1][0]}, {grid[-1][-1]}')
    grid[0][0] = 'F'
    grid[0][-1] = '7'
    grid[-1][0] = 'L'
    grid[-1][-1] = 'J'

    solved = False
    while not solved:
        knowable = dict()
        for i, row in enumerate(grid):
            for j, char in enumerate(row):
                if char != '.':
                    continue
                around = surrounding(row=i, col=j, grid=grid)
                dirs = connectable_directions(around)

                if dirs and len(dirs) <= 2:
                    knowable[(i,j)] = {"around": around, "dirs": dirs}

        for known, around in knowable.items():
            log.debug(f"{known} - {around}")
            #value = around_to_value(around)
            grid[known[0]][known[1]] = DIR_TO_VALUE[around['dirs']]

        log.debug(f"We know {len(knowable)}")
        solved = not knowable
        log.debug(f"Grid length {len(grid)}")
        if len(grid) == 10:
            print(grid[8])
            print(surrounding(row=8, col=0, grid=grid))
        display_grid(grid)
        print(knowable)

    return grid

def solve_the_part(data):
    grid = data_to_grid(data)
    grid = fill_grid(grid)
    ms = grid_microseconds(grid)
    display_grid(grid)
    print(ms)
    return ms


def part_one(data, attempt=False):
    result = solve_the_part(data)
    if attempt:
        submit(result, part="a", day=DAY, year=YEAR, reopen=False)
    return result


def part_two(data, attempt=False):
    result = None
    if attempt:
        submit(result, part="b", day=DAY, year=YEAR, reopen=False)
    return result


example = puzzle.examples[0]

example_final = '''
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J
'''.strip()

tiny = '''
F-7
|#|
L-J
'''.strip()

assert grid_microseconds(data_to_grid(tiny)) == 50104
assert grid_microseconds(data_to_grid(example_final)) == 1853455 == solve_the_part(example_final)

if not puzzle.answered_a:
    p1_ans = part_one(puzzle.input_data, attempt=True)

if not puzzle.answered_b:
    assert part_two(example.input_data) == int(example.answer_b)
    part_two(puzzle.input_data, attempt=True)
