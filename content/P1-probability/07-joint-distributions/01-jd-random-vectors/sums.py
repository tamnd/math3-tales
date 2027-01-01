"""The numbers of P1 7.1: a hundred kites with a height and a pull, the at-most table, and a kite that falls on a field."""
import random
from fractions import Fraction as Q
from itertools import product
from math import pi

# KITES[pull][height], heights in hundreds of metres, pulls in kilograms
KITES = {3: {1: 1, 2: 8, 3: 21}, 2: {1: 9, 2: 23, 3: 13}, 1: {1: 17, 2: 6, 3: 2}}
VALUES = (1, 2, 3)
HEIGHTS = {h: sum(KITES[p][h] for p in VALUES) for h in VALUES}
PULLS = {p: sum(KITES[p].values()) for p in VALUES}
ORDER = KITES[1][3] + KITES[2][3]


def at_most(x, y):
    """The number of kites with height at most x and pull at most y."""
    return sum(KITES[p][h] for p in VALUES for h in VALUES if h <= x and p <= y)


F = {(x, y): at_most(x, y) for x in VALUES for y in VALUES}
CORNERS = (F[3, 3], F[1, 3], F[3, 1], F[1, 1])
# Oliver's own at-most table, for heights 2 and 3 and pulls 2 and 3
INVENTED = {(2, 3): 60, (3, 3): 70, (2, 2): 20, (3, 2): 50}
MINUS = INVENTED[3, 3] - INVENTED[2, 3] - INVENTED[3, 2] + INVENTED[2, 2]


def quarter(n=200_000, seed=7):
    """The share of n random points of the unit square that are nearer than 1 to the corner."""
    r = random.Random(seed)
    return sum(r.random() ** 2 + r.random() ** 2 < 1 for _ in range(n)) / n


if __name__ == '__main__':
    assert sum(HEIGHTS.values()) == sum(PULLS.values()) == 100
    assert HEIGHTS == {1: 27, 2: 37, 3: 36} and PULLS == {3: 30, 2: 45, 1: 25} and PULLS[1] + PULLS[2] == 70
    assert ORDER == 15 and Q(36, 100) * 70 == Q(252, 10) and 36 + 70 - 100 == 6
    assert F == {(1, 3): 27, (2, 3): 64, (3, 3): 100, (1, 2): 26, (2, 2): 55, (3, 2): 70, (1, 1): 17, (2, 1): 23, (3, 1): 25}
    # the order from the at-most table: height more than 2, pull at most 2
    assert F[3, 2] - F[2, 2] == ORDER
    # each rectangle with whole corners, counted and by the corner rule
    for a, b, c, d in product(range(4), repeat=4):
        if a < b and c < d:
            count = sum(KITES[p][h] for p in VALUES for h in VALUES if a < h <= b and c < p <= d)
            assert count == at_most(b, d) - at_most(a, d) - at_most(b, c) + at_most(a, c) >= 0
    assert CORNERS == (100, 27, 25, 17) and 100 - 27 - 25 + 17 == 65 == 23 + 8 + 13 + 21
    assert MINUS == -20
    # the lists allow every whole number from 6 to 36: k high kites among the 70, the others among the 30
    assert [k for k in range(101) if k <= 36 and k <= 70 and 36 - k <= 30] == list(range(6, 37))
    # the field: a rectangle from the corner, and one in the middle
    assert Q(1, 2) * Q(3, 5) == Q(3, 10)
    assert Q(3, 4) * Q(3, 5) - Q(1, 4) * Q(3, 5) - Q(3, 4) * Q(1, 5) + Q(1, 4) * Q(1, 5) == Q(1, 2) * Q(2, 5) == Q(1, 5)
    assert round(pi / 4, 3) == .785 and abs(quarter() - pi / 4) < .004
    print('ok')
