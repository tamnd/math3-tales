"""The numbers of G1 5.2: lamps on a line, all small rooms, the three pairs of lamps, the folding machine and the ring.

The theorems are tcpt-thm-closed-in-compact, tcpt-thm-compact-in-hausdorff and tcpt-thm-compact-to-hausdorff.
"""
from fractions import Fraction as F
from itertools import chain, combinations
from math import cos, dist, pi, sin

X = F(6, 5)
PAIRS = (F(0), F(3, 4), F(1))
RUGS = [(-.1, .55), (.45, 1.1), (.2, .4), (.6, .8)]  # the first two are kept
ROOMS = [('', 'a', 'b', 'ab'), ('', 'a', 'ab'), ('', 'ab')]


def lamps(y, x=X):
    """Half of the distance between y and x, and the two lamps with this reach."""
    r = abs(x - y) / 2
    return r, (y - r, y + r), (x - r, x + r)


def covered(intervals, lo, hi):
    """Do these open intervals cover [lo, hi]?"""
    at = lo
    while True:
        far = max((b for a, b in intervals if a < at < b), default=None)
        if far is None:
            return False
        if far > hi:
            return True
        at = far


def tent(t):
    return 1 - abs(2 * t - 1)


def back(rug):
    """The points of [0, 1] that the folding machine sends into the rug: one or two intervals."""
    a, b = rug
    return [(a / 2, b / 2), (1 - b / 2, 1 - a / 2)] if b <= 1 else [(a / 2, 1 - a / 2)]


def topologies(points):
    """Each topology on a small set, as a set of frozensets."""
    parts = [frozenset(c) for c in chain.from_iterable(combinations(points, k) for k in range(len(points) + 1))]
    inner = [p for p in parts if 0 < len(p) < len(points)]
    for choice in chain.from_iterable(combinations(inner, k) for k in range(len(inner) + 1)):
        t = {frozenset(), frozenset(points), *choice}
        if all(u | v in t and u & v in t for u in t for v in t):
            yield t


def hausdorff(points, t):
    return all(any(x in u and y in v and not u & v for u in t for v in t) for x, y in combinations(points, 2))


def closed(points, t, c):
    return frozenset(points) - frozenset(c) in t


if __name__ == '__main__':
    # picture 1: chairs 2 and 5
    assert lamps(F(2), F(5)) == (F(3, 2), (F(1, 2), F(7, 2)), (F(7, 2), F(13, 2)))
    # the three rooms, and all rooms up to three chairs: a finite world is Hausdorff only if each set is open
    tops = [{frozenset(u) for u in room} for room in ROOMS]
    assert [hausdorff('ab', t) for t in tops] == [True, False, False] and not closed('ab', tops[1], 'a')
    assert [sum(1 for _ in topologies('abc'[:n])) for n in (1, 2, 3)] == [1, 4, 29]
    assert all(hausdorff('abc', t) == (len(t) == 8) for t in topologies('abc'))
    # in a small room each part is compact, so in a Hausdorff room each part must be closed
    assert all(closed('abc', t, c) for t in topologies('abc') if hausdorff('abc', t) for c in ('a', 'b', 'c', 'ab', 'bc'))
    # the first puzzle
    assert not hausdorff('abc', {frozenset(u) for u in ('', 'a', 'bc', 'abc')})
    # the twins: lamps of 1/10 and 1/100 share 1/200, and each pair of lamps shares half of the shorter reach
    assert 0 < F(1, 200) < min(F(1, 10), F(1, 100)) and all(0 < min(r, q) / 2 < min(r, q) for r in (F(1, 3), F(1, 999)) for q in (F(1, 2), F(1, 10**6)))
    # the table of the quarrels
    table = [lamps(y) for y in PAIRS]
    assert [float(r) for r, _, _ in table] == [.6, .225, .1]
    assert [tuple(map(float, u)) for _, u, _ in table] == [(-.6, .6), (.525, .975), (.9, 1.1)]
    assert [tuple(map(float, v)) for _, _, v in table] == [(.6, 1.8), (.975, 1.425), (1.1, 1.3)]
    assert covered([u for _, u, _ in table], F(0), F(1))
    small = table[2][2]
    assert all(v[0] <= small[0] and small[1] <= v[1] for _, _, v in table) and all(u[1] <= small[0] for _, u, _ in table)
    # without the end 0: the reach of the lamps of x = 0 goes to nothing
    assert [lamps(F(1, n), F(0))[0] for n in (10, 100)] == [F(1, 20), F(1, 200)]
    # the second puzzle
    two = [lamps(y, F(3, 2)) for y in (F(0), F(1))]
    assert [r for r, _, _ in two] == [F(3, 4), F(1, 4)] and two[0][1][1] == two[1][1][0] == F(3, 4)
    more = lamps(F(7, 10), F(3, 2))
    assert not covered([u for _, u, _ in two], F(0), F(1)) and covered([u for _, u, _ in two] + [more[1]], F(0), F(1)) and more[0] == F(2, 5)
    # the folding machine: rugs carried back, and the first two are enough on both sides
    assert covered(RUGS[:2], 0, 1) and covered(back(RUGS[0]) + back(RUGS[1]), 0, 1)
    for a, b in RUGS:
        assert all((a < tent(t) < b) == any(p < t < q for p, q in back((a, b))) for t in ((k + .5) / 1000 for k in range(1000)))
    # 1/x on the string without its end 0
    assert [round(1 / x) for x in (.1, .01, .001)] == [10, 100, 1000]
    # the ring: 0.99 and 0 are near on the ring and far on the string
    ring = lambda t: (cos(2 * pi * t), sin(2 * pi * t))  # noqa: E731
    assert dist(ring(.99), ring(0)) < .063 and .99 - 0 > .9
    print('ok')
