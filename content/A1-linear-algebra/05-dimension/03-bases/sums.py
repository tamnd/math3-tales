"""Every number of A1 5.3 that a reader can check. A card is a list of turns: Thomas, William, the spare key."""
from fractions import Fraction as F
from itertools import product

T, W, C = (2, 1), (-1, 0), (1, 1)
HOME = (1, 1, -1)                                            # Oliver's walk: Thomas, William, the spare back


def bolts(card):
    return tuple(sum(F(n) * k[i] for n, k in zip(card, (T, W, C), strict=True)) for i in (0, 1))


CARDS = {'Clara': ((1, 1), (1, 1, 0), (0, 0, 1)), 'gate': ((3, 1), (1, -1, 0), (0, -2, 1)),
         'cellar': ((1, 0), (0, -1, 0), (1, 0, -1)), 'hens': ((0, 3), (3, 6, 0), (1, 4, 2))}
TIMES = {'Clara': 1, 'gate': 1, 'cellar': -1, 'hens': 2}
for door, (mark, oliver, edmund) in CARDS.items():
    assert bolts(oliver) == bolts(edmund) == mark
    assert tuple(a - b for a, b in zip(oliver, edmund, strict=True)) == tuple(TIMES[door] * h for h in HOME)
assert bolts(HOME) == (0, 0)
assert bolts((1, 0, 1)) == (3, 2)                            # William at the gate: a line of one card and a line of the other
assert bolts((5, 8, -2)) == bolts((7, 10, -4)) == (0, 3)     # Oliver's third and fourth card for the hen house
# without the spare no card has a partner
seen = {}
for t, w in product(range(-9, 10), repeat=2): assert seen.setdefault(bolts((t, w, 0)), (t, w)) == (t, w)
assert all(bolts((t, 0, 0)) != (1, 1) for t in range(-9, 10))    # Thomas's key alone: no card for Clara
# the four patterns
P = ((1, 1, 1, 1), (1, -1, 1, -1), (1, 1, -1, -1), (1, -1, -1, 1))      # all, left minus right, top minus bottom, corners
assert tuple(sum(c * p[i] for c, p in zip((5, 1, 2, 1), P, strict=True)) for i in range(4)) == (9, 5, 3, 3)
assert tuple(sum(a * b for a, b in zip((9, 5, 3, 3), p, strict=True)) for p in P) == (20, 4, 8, 4)
assert tuple(sum(c * p[i] for c, p in zip((3, 0, -1, 2), P, strict=True)) for i in range(4)) == (4, 0, 2, 6)   # puzzle 3
# puzzle 1: the bases (1, 1), (1, -1): (4, 2) is 3 and 1; puzzle 2: the half cards
assert (3 + 1, 3 - 1) == (4, 2)
assert bolts((F(1, 2), F(-3, 2), F(1, 2))) == (3, 1)
print('ok')
