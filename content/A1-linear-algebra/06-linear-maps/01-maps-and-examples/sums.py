"""The numbers of A1 6.1: which gates keep the two rules, and where the shadow of Oliver stands after the red one."""
from fractions import Fraction as F
from itertools import product


def add(u, v):
    return tuple(a + b for a, b in zip(u, v, strict=True))


def times(c, v):
    return tuple(c * a for a in v)


def stretch(v): return (2 * v[0], v[1])
def lean(v): return (v[0] + v[1], v[1])
def flat(v): return (v[0], 0)
def red(v): return (v[0] + 1, v[1])
def blue(v): return (v[0] - 1, v[1])
def fold(v): return (abs(v[0]), v[1])
def swap(v): return (v[1], v[0])
def total(v): return (v[0] + v[1], 0)
def multiply(v): return (v[0] * v[1], 0)
def pair(v): return blue(red(v))


ARROWS = list(product(range(-3, 4), repeat=2))


def keeps(gate):
    one = all(gate(add(u, v)) == add(gate(u), gate(v)) for u in ARROWS for v in ARROWS)
    two = all(gate(times(c, v)) == times(c, gate(v)) for c in (F(1, 2), 0, 1, 3, 7, -1) for v in ARROWS)
    return one and two


# the story
assert stretch((3, 2)) == (6, 2) and stretch((-1, 4)) == (-2, 4)
u, v = (1, 2), (3, 1)
assert stretch(u) == (2, 2) and stretch(v) == (6, 1) and add(stretch(u), stretch(v)) == (8, 3) == stretch(add(u, v))
assert add(u, v) == (4, 3)
assert red(u) == (2, 2) and red(v) == (4, 1) and add(red(u), red(v)) == (6, 3) and red(add(u, v)) == (5, 3)
assert red((0, 0)) == (1, 0) and all(g((0, 0)) == (0, 0) for g in (stretch, lean, flat, fold, swap, total, multiply))

# the table and the play
assert all(keeps(g) for g in (stretch, lean, flat)) and not keeps(red) and not keeps(fold)
assert fold(add(u, v)) == add(fold(u), fold(v)) and fold(add((1, 2), (-3, 1))) != add(fold((1, 2)), fold((-3, 1)))

# the shadow: feet, head and hand
assert [red(p) for p in ((0, 0), (0, 3), (1, 2))] == [(1, 0), (1, 3), (2, 2)]

# the puzzles
assert keeps(swap) and keeps(total) and not keeps(multiply)
assert add(multiply((1, 0)), multiply((0, 1))) == (0, 0) and multiply((1, 1)) == (1, 0)
assert add((1, 1), (1, -1)) == (2, 0) and add((3, 1), (1, -1)) == (4, 0)
assert add(times(3, (1, 1)), times(2, (1, -1))) == (5, 1) and add(times(3, (3, 1)), times(2, (1, -1))) == (11, 1)
assert keeps(pair) and not keeps(blue)

# the cards
assert 27 + 27 == 54 and F(560 * 200, 70) == 1600 and F(560 * 350, 70) == 2800 and F(350, 70) == 5
