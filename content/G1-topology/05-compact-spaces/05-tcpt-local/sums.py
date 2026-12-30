"""The numbers of G1 5.5: hand luggage, the hole between the fractions, nine rugs, the lamp and the knot.

The theorems are those of the handbook section tcpt-local: one point more gives a compact space, it is Hausdorff exactly if the
old space is Hausdorff and locally compact, and the line, the plane and N give the circle, the sphere and the set of all 1/n with 0.
"""
from fractions import Fraction as F
from itertools import chain, combinations

LUGGAGE = [(1000, 999, 1001), (F(1, 100), F(1, 200), F(3, 200)), (3, 2, 4), (F(1, 1000), F(1, 2000), F(1, 500))]
DIGITS = [F(14, 10), F(141, 100), F(1414, 1000), F(14142, 10000)]
PLACES = (0, 1, 2, 3, 10, -10)
RUGS = [(F(-41, 4) + F(5, 2) * k, F(-41, 4) + F(5, 2) * k + 3) for k in range(8)]


def bead(t):
    """The place on the ring whose shadow is t: across and up. The lamp is at (0, 1)."""
    t = F(t)
    return 2 * t / (t * t + 1), (t * t - 1) / (t * t + 1)


def subsets(points):
    return [frozenset(c) for c in chain.from_iterable(combinations(points, k) for k in range(len(points) + 1))]


def topologies(points):
    inner = [p for p in subsets(points) if 0 < len(p) < len(points)]
    for choice in subsets(inner):
        t = {frozenset(), frozenset(points), *choice}
        if all(u | v in t and u & v in t for u in t for v in t):
            yield t


def hausdorff(points, t):
    return all(any(p in u and q in v and not u & v for u in t for v in t) for p, q in combinations(points, 2))


if __name__ == '__main__':
    assert all(a < p < b for p, a, b in LUGGAGE) and all(0 < a and b < 1 for p, a, b in LUGGAGE if p < 1)
    # the bites at fractions: below the hole, and nearer each time
    assert all(x * x < 2 < (x + F(1, 10 ** k)) ** 2 for k, x in enumerate(DIGITS, 1)) and F(7, 5) == DIGITS[0]
    # eight pieces of length 3 cover the piece from -10 to 10, seven with the same overlap do not
    assert all(b - a == 3 for a, b in RUGS) and all(RUGS[k][1] - RUGS[k + 1][0] == F(1, 2) for k in range(7))
    assert RUGS[0][0] < -10 and 10 < RUGS[-1][1] and 3 + 6 * F(5, 2) < 20 and len(RUGS) + 1 == 9
    # the lamp: each bead is on the ring, and lamp, bead and shadow lie on one line
    for t in range(-60, 61):
        x, y = bead(F(t, 4))
        assert x * x + y * y == 1 and x == F(t, 4) * (1 - y) and y < 1
    assert [bead(t) for t in (0, 1, 2, 3)] == [(0, -1), (1, 0), (F(4, 5), F(3, 5)), (F(3, 5), F(4, 5))]
    assert [round(float(v), 3) for v in bead(10)] == [.198, .980] and bead(-10) == (-bead(10)[0], bead(10)[1])
    assert all(bead(t + 1)[1] > bead(t)[1] and bead(-t - 1)[1] > bead(-t)[1] for t in range(100))  # farther away means nearer to the lamp
    # all worlds with three points and a knot: the rule gives a topology, and Hausdorff stays Hausdorff (finite worlds are locally compact)
    for t in topologies('abc'):
        full = frozenset('abc*')
        new = t | {full - (frozenset('abc') - u) for u in t}
        assert all(u | v in new and u & v in new for u in new for v in new) and frozenset() in new and full in new
        assert hausdorff('abc*', new) == hausdorff('abc', t) and frozenset('*') in new  # the knot sits alone
    print('ok')
