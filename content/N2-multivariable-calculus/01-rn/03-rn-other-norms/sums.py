"""Checks each number of N2 1.3: the rock, the place where the mule sits, the three shapes, the puzzles, the chess board and the play."""
from itertools import product
from math import hypot, isclose, sqrt


def mule(p): return sum(abs(a) for a in p)
def crow(p): return hypot(*p)
def clear(p): return max(abs(a) for a in p)


ROCK, MEAL = (4, 3), 5
assert (mule(ROCK), crow(ROCK), clear(ROCK)) == (7, 5, 4)
way = [(i, 0) for i in range(5)]+[(4, j) for j in range(1, 4)]
sits = way[MEAL]
assert sits == (4, 1) and mule(sits) == 5 and round(crow(sits), 1) == 4.1 and isclose(crow(sits), sqrt(17)) and ROCK[1]-sits[1] == 2 == mule(ROCK)-MEAL
# the morning: 9 o'clock, one hour of shovels, a mule with ten minutes for a length, the argument until half past eleven
assert 4*15 == 60 and 3*15 == 45 and 7*15 == 105 < 120 and 10*60+5*10 == 10*60+50 < 11*60+30 < 9*60+180 == 12*60

# the shapes, and that they lie in each other
GRID = list(product(range(-60, 61), repeat=2))
for p in GRID:
    assert clear(p) <= crow(p)+1e-9 <= mule(p)+2e-9 <= 2*clear(p)+3e-9
assert all(mule(p) == 5 for p in ((5, 0), (4, 1), (3, 2), (2, 3), (1, 4))) and clear((5, 5)) == clear((5, 2)) == 5
assert mule((2.5, 2.5)) == 5 and all(mule((a/10, b/10)) <= 5+1e-9 for a in range(-25, 26) for b in range(-25, 26))
assert (clear((3, 2)), round(crow((3, 2)), 1), mule((3, 2))) == (3, 3.6, 5)
for p in ((1, -2, 0, 2), (3, 3, 3), (0, 0, 7, 1, 1)): assert clear(p) <= crow(p) <= mule(p) <= len(p)*clear(p)

# the king: the numbers of moves on the board are found by a search
def moves(steps, to):
    seen, now, n = {(0, 0)}, {(0, 0)}, 0
    while to not in seen:
        now = {(a+u, b+v) for a, b in now for u, v in steps if 0 <= a+u < 8 and 0 <= b+v < 8}-seen
        seen |= now
        n += 1
    return n
KING = [s for s in product((-1, 0, 1), repeat=2) if any(s)]
assert moves(KING, (7, 0)) == 7 == moves(KING, (7, 7)) and moves([s for s in KING if mule(s) == 1], (7, 7)) == 14


# the puzzles
assert (mule((-2, -1)), round(crow((-2, -1)), 2), clear((-2, -1))) == (3, 2.24, 2)
assert all((mule(p) == clear(p)) == (0 in p) for p in GRID)

# the play
G = list(product(range(-5, 6), repeat=2))
assert sorted(p for p in G if crow(p) == 5 and mule(p) > 5) == sorted((a*s, b*t) for a, b in ((3, 4), (4, 3)) for s in (1, -1) for t in (1, -1))
assert len([p for p in G if mule(p) == 5]) == 20 and max(mule(p) for p in G if clear(p) == 5) == 10
assert not [p for p in G if crow(p) > mule(p)+1e-9]
print('N2 1.3: all numbers are right')
