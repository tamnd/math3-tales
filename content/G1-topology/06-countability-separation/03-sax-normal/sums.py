"""The fences of G1 6.3: the road and the canal, the two foremen with their turns, and the queue."""
from fractions import Fraction as F
from itertools import combinations
from math import hypot

PLACES = (1, 10, 100, 1000)                    # east of the bridge: here the canal y = 1/x lies 1/x above the road y = 0
WIDTH, FROM = F(4, 100), F(25, 2)                  # a fence of this width on each side is too wide everywhere east of FROM
HOUSES = ((10, .02), (10, .07))                # two houses between the road and the canal


def to_road(x, y):
    """The distance to the road, which is the half line y = 0 with x >= 1."""
    return hypot(min(x - 1, 0), y)


def to_canal(x, y, low=1.0, high=2000.0):
    """The distance to the canal y = 1/x with x >= 1, for a house with y <= 1/x: a search for the nearest point."""
    for _ in range(9):
        step = (high - low) / 400
        best = min((low + k * step for k in range(401)), key=lambda t: hypot(t - x, 1 / t - y))
        low, high = max(1, best - 2 * step), best + 2 * step
    return hypot(best - x, 1 / best - y)


# The two foremen: closed groups on Long Street, and districts whose closures do not touch the other group.
SMITHS = [(F(1), F(2)), (F(5), F(6))]
STARS = [(F(3), F(4)), (F(7), F(8))]
U = [(F(1, 2), F(26, 10)), (F(44, 10), F(66, 10))]
V = [(F(24, 10), F(46, 10)), (F(64, 10), F(86, 10))]


def cut(piece, others):
    """The open interval piece without the closed intervals of others. Here one interval is left each time."""
    a, b = piece
    for c, d in others:
        if c <= a < d:
            a = d
        elif c < b <= d:
            b = c
        else:
            assert d <= a or b <= c  # nothing to cut
    assert a < b
    return a, b


def meet(p, q):
    return max(p[0], q[0]) < min(p[1], q[1])


U_CUT = [cut(U[n], V[:n + 1]) for n in range(2)]
V_CUT = [cut(V[n], U[:n + 1]) for n in range(2)]


def reserve(group, others):
    """The queue: each person of the group takes his place and all places before it, up to the last person of the others."""
    return {a: range(max([b for b in others if b < a], default=-1) + 1, a + 1) for a in group}


if __name__ == '__main__':
    # The gap gets smaller than each number, so the two closed sets have distance 0 and no common point.
    assert [F(1, x) for x in PLACES] == [1, F(1, 10), F(1, 100), F(1, 1000)]
    assert all(F(1, x) < 2 * WIDTH for x in range(13, 2000)) and 1 / FROM == 2 * WIDTH
    (a, b), (c, d) = [(round(to_road(*h), 3), round(to_canal(*h), 3)) for h in HOUSES]
    assert (a, b, c, d) == (.02, .08, .07, .03)
    # The distance to a set changes by at most the step that one makes, so a house whose two distances differ may move a little.
    for x, y in HOUSES:
        gap = abs(to_road(x, y) - to_canal(x, y))
        for dx, dy in ((.4, 0), (-.4, 0), (0, .4), (0, -.4), (.28, .28)):
            q = (x + dx * gap, y + dy * gap)
            assert (to_road(*q) < to_canal(*q)) == (to_road(x, y) < to_canal(x, y))
    # The foremen: the districts cover their own groups, their closures miss the other group, and they overlap before the cuts.
    for own, other, mine in ((SMITHS, STARS, U), (STARS, SMITHS, V)):
        assert all(any(p < a and b < q for p, q in mine) for a, b in own)
        assert all(q < a or b < p for p, q in mine for a, b in other)
    assert meet(U[0], V[0]) and meet(U[1], V[0]) and meet(U[1], V[1])
    assert U_CUT == [(F(1, 2), F(24, 10)), (F(46, 10), F(64, 10))] and V_CUT == [(F(26, 10), F(46, 10)), (F(66, 10), F(86, 10))]
    assert not any(meet(p, q) for p in U_CUT for q in V_CUT)
    assert all(any(p < a and b < q for p, q in U_CUT) for a, b in SMITHS) and all(any(p < a and b < q for p, q in V_CUT) for a, b in STARS)
    # The queue, for each choice of two groups among eight places. The general case is prop:sax-well-ordered-normal in the handbook.
    for k in range(1, 5):
        for group in combinations(range(8), k):
            rest = [p for p in range(8) if p not in group]
            for j in range(1, len(rest) + 1):
                for others in combinations(rest, j):
                    first = {p for r in reserve(group, others).values() for p in r}
                    second = {p for r in reserve(others, group).values() for p in r}
                    assert set(group) <= first and set(others) <= second and not first & second
    # Compact Hausdorff, metric and regular Lindelof spaces are normal: thm:sax-compact-normal, thm:sax-metric-normal, thm:sax-lindelof-normal.
    print('ok')
