# /// script
# dependencies = ['advent-of-code-data']
# ///
from aocd import get_data, submit
from collections import Counter

DAY=1

data = get_data(year=2026, day=DAY)

sample_data = '''
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
'''

def part_one(data, attempt=False):
    data = [int(i) for i in data.split()]
    c = Counter(data)
    print(c.most_common(3)) 
    values = []
    for v,_ in c.most_common(3):
        values.append(v)

    result = values[0]*values[1]*values[2]
    print(result)

    if attempt:
        submit(result, part="a", day=DAY, year=2026, reopen=False)
    return result


def part_two(data, attempt=False):
    data = [int(i) for i in data.split()]
    c = Counter(data)
    values = []
    for v,_ in c.most_common()[-3:]:
        values.append(v)

    result = values[0]*values[1]*values[2]
    print(result)
    if attempt:
        submit(result, part="b", day=DAY, year=2026, reopen=False)
    return result


part_one(sample_data)
part_one(data, attempt=True)

part_two(sample_data)
part_two(data, attempt=True)
