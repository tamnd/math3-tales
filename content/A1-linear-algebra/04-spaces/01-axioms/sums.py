"""Every number of A1 4.1 that a reader can check. A picture of the practice board is a list of nine numbers."""
from fractions import Fraction as F
from itertools import product

PLUS = (0, 6, 0, 6, 6, 6, 0, 6, 0)
CROSS = (7, 0, 7, 0, 7, 0, 7, 0, 7)


def lamp(x):
    """What a lamp shows for a number: never below dark, never above ten."""
    return max(0, min(10, x))


def add(u, v, c=1):
    return tuple(a + c * b for a, b in zip(u, v, strict=True))


# on the lamps: the handle stops at ten
both = tuple(lamp(x) for x in add(PLUS, CROSS))
back = tuple(lamp(x) for x in add(both, CROSS, -1))
assert both == (7, 6, 7, 6, 10, 6, 7, 6, 7) and back == (0, 6, 0, 6, 3, 6, 0, 6, 0)
# on the paper: nothing is lost
assert add(PLUS, CROSS) == (7, 6, 7, 6, 13, 6, 7, 6, 7) and add(add(PLUS, CROSS), CROSS, -1) == PLUS
# twice as bright and then half of it: law 7 fails on a lamp too
assert F(1, 2) * lamp(2 * 8) == 5 and F(1, 2) * (2 * 8) == 8

week = (-4, -2, 0, 3, 1, -1, 2)                              # seven mornings
assert add(week, week, -1) == (0,) * 7
assert add((1, 2), (3, -1)) == (4, 1)                        # 1 + 2x and 3 - x make 4 + x

# the world of the money changer: "add" is times, "multiply by c" is the power c
some = [F(1, 5), F(1, 2), F(1), F(2), F(5)]
for u, v, w in product(some, repeat=3):
    assert u * v > 0 and u * v == v * u and (u * v) * w == u * (v * w) and u * 1 == u and u * (1 / u) == 1
for u, v, a, b in product(some, some, range(-2, 4), range(-2, 4)):
    assert u ** a > 0 and (u ** b) ** a == u ** (a * b) and u ** 1 == u
    assert (u * v) ** a == u ** a * v ** a and u ** (a + b) == u ** a * u ** b
assert F(2) ** 3 == 8 and 1 / F(5) == F(1, 5)                # puzzle 3
assert add((0, 1, 1), (1, 0, -1)) == (1, 1, 0)               # puzzle 1: x + x² and 1 - x² make 1 + x
assert F(1, 2) * 1 != int(F(1, 2) * 1)                       # puzzle 2: half of the arrow (1, 0)

top = 15                                                     # the loudness of a telephone, in steps
level = top - 3
assert min(top, level + 5) - 5 == level - 2
