# 2026

**2026-12-01 18:23:03** - As usual, I'm using
[aocd](https://pypi.org/project/advent-of-code-data/) to fetch my data.

## Day 1

[[`day_01.py`]]
As usual, Day 1 is pretty easy. Python's Counter makes this a trivial problem.

## Day 2

[[`day_02.py`]]

This wasn't really awful, except that I was *very* tired. If you've ever coded
on too-little sleep then you know. Part 1 was pretty trivial again. Previous
AOC's exposed me to deque and I almost never use it, but if you need it it's
great.

The biggest thing that tripped me up was not realizing I needed to
`rotate(-1)`.

## Day 3

[[`day_03.py`]]

All in all, not *too* bad. In prior years I may have just given up at this
point because the effort wasn't really proportionate to the reward of just
like... some fake internet points.

Part A was, again, pretty trivial.

Part B I actually figured out the skewed part pretty quick. What I struggled
with was incorporating the skew into the overall process. I'm pretty certain
there are some *faster* ways to do it -- I'm likely doing duplicate work when
generating squares. Pre-computing all of the square coordinates and then
comparing values would likely be much faster, but I probably won't come back
and play with it. I did think about using `textual` to help visualize the
problem process. :shrug:
