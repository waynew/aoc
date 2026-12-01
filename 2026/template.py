# /// script
# dependencies = ['advent-of-code-data']
# ///
from aocd import get_data, submit
from collections import Counter

DAY=-1
YEAR=2026

data = get_data(year=YEAR, day=DAY)

sample_data = '''
'''.strip()
expected_part_one = expected_part_two = None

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


assert part_one(sample_data) == expected_part_one
part_one(data)

assert part_two(sample_data) == expected_part_two
part_two(data)
