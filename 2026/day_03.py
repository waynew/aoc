# /// script
# dependencies = ['advent-of-code-data']
# ///
import copy
from collections import Counter, namedtuple

from aocd import get_puzzle, submit

DAY = 3
YEAR = 2026

puzzle = get_puzzle(year=YEAR, day=DAY)
Point = namedtuple("Point", "row,col")


def data_to_grid(data):
    grid = [list(row) for row in data.splitlines()]
    return grid


def squares_from_here(here, grid, grid_aligned=True):
    squares = set()
    exhausted = False

    offset = 0
    while not exhausted:
        offset += 1
        if not grid_aligned:
            squares.update(skewed_squares(here, grid, size=offset))
        try:
            origin = here
            top_right = Point(row=here.row, col=here.col + offset)
            bottom_left = Point(row=here.row + offset, col=here.col)
            bottom_right = Point(row=here.row + offset, col=here.col + offset)
            points = (origin, top_right, bottom_left, bottom_right)
            items = tuple(grid[p.row][p.col] for p in points)
            tree = "#"
            if all(item == tree for item in items):
                squares.add(tuple(sorted(points)))
        except IndexError:
            exhausted = True

    return squares


def skewed_squares(here, grid, size):
    col = here.col
    max_size = len(grid[0]) - col
    squares = set()
    for offset in range(0, len(grid)):
        if (
            size - offset < 0
            or here.col + size >= len(grid[0])
            or here.row + size >= len(grid)
        ):
            continue
        points = (
            Point(row=here.row, col=here.col + offset),
            Point(row=here.row + offset, col=here.col + size),
            Point(row=here.row + size, col=here.col + size - offset),
            Point(row=here.row + size - offset, col=here.col),
        )

        try:
            items = tuple(grid[p.row][p.col] for p in points)
        except IndexError:
            breakpoint()

        tree = "#"
        if all(item == tree for item in items):
            squares.add(tuple(sorted(points)))
            # draw_points(points, grid=grid, char='@')
    return squares


def grid_to_str(grid):
    return "\n".join("".join(row) for row in grid)


def draw_points(points, char="#", grid=None):
    max_row = max(p.row for p in points) + 1
    max_col = max(p.col for p in points) + 1
    if grid is None:
        row = ["."] * max_col
        grid = [row[:] for _ in range(max_row)]
    else:
        grid = copy.deepcopy(grid.copy())
    for p in points:
        grid[p.row][p.col] = char
    print()
    print(("0123456789" * 100)[: len(grid[0])])
    print(grid_to_str(grid))


def part_one(data, attempt=False):
    # print(data)
    data = data_to_grid(data)
    squares = []
    for row in range(len(data)):
        # print(f'searching row {row}')
        for col in range(len(data[0])):
            # print(f'\tsearching col {col}')
            squares.extend(squares_from_here(here=Point(row=row, col=col), grid=data))
    result = len(squares)
    if attempt:
        submit(result, part="a", day=DAY, year=YEAR, reopen=False)
    return result


def part_two(data, attempt=False, debug=False):
    data = data_to_grid(data)
    squares = []
    for row in range(len(data)):
        for col in range(len(data[0])):
            squares.extend(
                squares_from_here(
                    here=Point(row=row, col=col), grid=data, grid_aligned=False
                )
            )

    if debug:
        for square in squares:
            print(grid_to_str(data))
            print("---")
            draw_points(square, grid=data, char="!")

    result = len(squares)
    if attempt:
        submit(result, part="b", day=DAY, year=YEAR, reopen=False)
    return result


example = puzzle.examples[0]

# assert part_one(example.input_data) == int(example.answer_a)
# part_one(puzzle.input_data, attempt=True)

for example in (puzzle.examples[3], puzzle.examples[15]):
    assert part_two(example.input_data, debug=True) == int(example.answer_b)

part_two(puzzle.input_data, attempt=True)
