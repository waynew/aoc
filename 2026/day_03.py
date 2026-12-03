# /// script
# dependencies = ['advent-of-code-data']
# ///
from aocd import get_puzzle, submit
from collections import Counter, namedtuple

DAY=3
YEAR=2026

puzzle = get_puzzle(year=YEAR, day=DAY)
Point = namedtuple('Point', 'row,col')

def data_to_grid(data):
    grid = [list(row) for row in data.splitlines()]
    return grid

def squares_from_here(here, grid, grid_aligned=True):
    squares = []
    exhausted = False

    col = here.col
    max_size = len(grid[0])-col
    for size in range(1, 10):
        for offset in range(0, 10):
            if size-offset < 0:
                continue
            print()
            draw_points((
                Point(row=0, col=0+offset),
                Point(row=0+offset, col=size),
                Point(row=size, col=size-offset),
                Point(row=size-offset, col=0),
            ))
            time.sleep(1)



    return squares


def skewed_squares(here, grid, offset):
    for skew in range(1, offset):
        origin = here
        top_right = Point(row=here.row+skew, col=here.col+offset)
        bottom_right = Point(row=here.row+offset+skew, col=here.col+offset-skew)
        bottom_left = Point(row=here+offset-skew, col=here.col+offset-skew)
        points = (origin, top_right, bottom_left, bottom_right)

def grid_to_str(grid):
    return '\n'.join(''.join(row) for row in grid)

def draw_points(points, char='#', grid=None):
    max_row = max(p.row for p in points)+1
    max_col = max(p.col for p in points)+1
    if grid is None:
        row = ['.']*max_col
        grid = [row[:] for _ in range(max_row)]
    for p in points:
        grid[p.row][p.col] = '#'
    print(('0123456789'*100)[:len(grid[0])])
    print(grid_to_str(grid))
    print(grid)

def part_one(data, attempt=False):
    #print(data)
    data = data_to_grid(data)
    squares = []
    for row in range(len(data)):
        #print(f'searching row {row}')
        for col in range(len(data[0])):
            #print(f'\tsearching col {col}')
            squares.extend(squares_from_here(here=Point(row=row, col=col), grid=data))
    result = len(squares)
    if attempt:
        submit(result, part="a", day=DAY, year=YEAR, reopen=False)
    return result


def part_two(data, attempt=False):
    data = data_to_grid(data)
    squares = []
    for row in range(len(data)):
        #print(f'searching row {row}')
        for col in range(len(data[0])):
            #print(f'\tsearching col {col}')
            squares.extend(squares_from_here(here=Point(row=row, col=col), grid=data, grid_aligned=False))
    result = len(squares)
    if attempt:
        submit(result, part="b", day=DAY, year=YEAR, reopen=False)
    return result


draw_points((Point(row=10, col=10),))
print('='*100)
draw_points((
    Point(row=0, col=0),
    Point(row=0, col=4),
    Point(row=4, col=4),
    Point(row=4, col=0),
))

print()
draw_points((
    Point(row=0, col=0+1),
    Point(row=0+1, col=4),
    Point(row=4, col=4-1),
    Point(row=4-1, col=0),
))

print()
draw_points((
    Point(row=0, col=0+2),
    Point(row=0+2, col=4),
    Point(row=4, col=4-2),
    Point(row=4-2, col=0),
))

print()
offset = 3
draw_points((
    Point(row=0, col=0+offset),
    Point(row=0+offset, col=4),
    Point(row=4, col=4-offset),
    Point(row=4-offset, col=0),
))

import time
for size in range(1, 3):
    for offset in range(0, 10):
        if size-offset < 0:
            continue
        print()
        draw_points((
            Point(row=0, col=0+offset),
            Point(row=0+offset, col=size),
            Point(row=size, col=size-offset),
            Point(row=size-offset, col=0),
        ))
        time.sleep(1)

exit()

example = puzzle.examples[0]

#assert part_one(example.input_data) == int(example.answer_a)
#part_one(puzzle.input_data, attempt=True)

#for i in range(len(puzzle.examples)):
#    if puzzle.examples[i].answer_b is None:
#        continue
#    print(f'====\n{i}')
#    print(puzzle.examples[i].answer_b)
#    print(puzzle.examples[i].input_data)

for example in (puzzle.examples[3], puzzle.examples[15]):
    assert part_two(example.input_data) == int(example.answer_b)

part_two(puzzle.input_data, attempt=True)
