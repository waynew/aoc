# /// script
# dependencies = ['advent-of-code-data']
# ///
from collections import Counter, deque

from aocd import get_puzzle, submit

DAY = 2
YEAR = 2026

puzzle = get_puzzle(year=YEAR, day=DAY)
print(dir(puzzle))


def make_distance_map(colors):
    wheel = deque(colors)
    map = {}
    for color in colors:
        map.setdefault(color, {})
        print(color, wheel[0])
        for i, step_to in enumerate(wheel):
            map[color][step_to] = i or 6
        wheel.rotate(-1)
    return map


map = make_distance_map("roygbv")
print(map)


def part_one(data, attempt=False):
    # print(data)
    total_steps = 0
    pos = "r"
    for i in data:
        steps = map[pos][i]
        # print(f"{pos} to {i} - {steps}")
        total_steps += steps
        pos = i
    result = total_steps
    # print(result)
    if attempt:
        submit(result, part="a", day=DAY, year=YEAR, reopen=False)
    return result


def part_two(data, attempt=False):
    counts = Counter(data)
    counts.pop(".", None)
    order = []
    order.extend("r" * counts["r"])
    del counts["r"]
    pos = "r"
    while counts:
        from_here = [(map[pos][letter], letter) for letter in counts]
        from_here.sort(reverse=True)
        order.extend(from_here[0][1] * counts.pop(from_here[0][1]))

    data = "".join(order)
    print(data)
    total_steps = 0
    pos = "r"
    for i in data:
        steps = map[pos][i]
        # print(f"{pos} to {i} - {steps}")
        total_steps += steps
        pos = i
    result = total_steps

    if attempt:
        submit(result, part="b", day=DAY, year=YEAR, reopen=False)
    return result


example = puzzle.examples[0]

# print(example.answer_a)
print(part_one("obbvb"))
print(part_one("roygbv"))
print(part_one("vbgyor"))
print(part_one("vvvvvv"))
print(int(example.answer_a), part_one("vvvvvv"))
assert part_one("vvvvvv") == int(example.answer_a)
part_one(puzzle.input_data, attempt=True)

print("=" * 50)

print("rybryb", part_two("rybryb"))
print("vrvbvg", part_two("vrvbvg"))
print("groovyyoyo", part_two("groovyyoyo"))
print("roygbvroygbvroygbv", part_two("roygbvroygbvroygbv"))
assert part_two("roygbvroygbvroygbv") == int(example.answer_b)
part_two(puzzle.input_data, attempt=True)
