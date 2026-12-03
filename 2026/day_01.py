# /// script
# dependencies = ['advent-of-code-data']
# ///
from collections import Counter

from aocd import get_puzzle, submit

DAY = 1

puzzle = get_puzzle(year=2026, day=DAY)


def part_one(data, attempt=False):
    data = [int(i) for i in data.split()]
    c = Counter(data)
    print(c.most_common(3))
    values = []
    for v, _ in c.most_common(3):
        values.append(v)

    result = values[0] * values[1] * values[2]
    print(result)

    if attempt:
        submit(result, part="a", day=DAY, year=2026, reopen=False)
    return result


def part_two(data, attempt=False):
    data = [int(i) for i in data.split()]
    c = Counter(data)
    values = []
    for v, _ in c.most_common()[-3:]:
        values.append(v)

    result = values[0] * values[1] * values[2]
    print(result)
    if attempt:
        submit(result, part="b", day=DAY, year=2026, reopen=False)
    return result


example = puzzle.examples[0]

assert part_one(example.input_data) == int(example.answer_a)
part_one(puzzle.input_data, attempt=True)

assert part_two(example.input_data) == int(example.answer_b)
part_two(puzzle.input_data, attempt=True)
