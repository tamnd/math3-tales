"""The numbers of G1 10.5: the hermits' floor, the floors of Long Street, one distance over all floors, and the cities without a ruler."""
from fractions import Fraction as F
from itertools import combinations


def hermit(who, x):
    """The painting of one hermit: his own house is black (1), each other house is white (0)."""
    return F(who == x)


def rug(n, k):
    """Rug k of floor n in Long Street, without its two ends."""
    return F(k - 1, 2 ** n), F(k + 1, 2 ** n)


def shade(n, k, x):
    """The painting of this rug: black in the middle, evenly lighter up to the ends, white outside."""
    return max(F(0), 1 - abs(F(x) * 2 ** n - k))


def greatest(n, x, y):
    """The greatest difference between x and y on floor n. Only rugs near x or y can show one."""
    low, high = int(min(F(x), F(y)) * 2 ** n) - 2, int(max(F(x), F(y)) * 2 ** n) + 3
    return max(abs(shade(n, k, x) - shade(n, k, y)) for k in range(low, high))


def distance(x, y, floors):
    return sum(F(1, 2 ** n) * greatest(n, x, y) for n in range(1, floors + 1))


def layer(k, x):
    """Victor's painting number k for the rug (1, 4): black on A_k, from 1 + 1/2^k to 4 - 1/2^k, white outside (1, 4)."""
    x, edge = F(x), F(1, 2 ** k)
    return max(F(0), min(F(1), (x - 1) / edge, (4 - x) / edge))


def stack(x, layers=40):
    return sum(F(1, 2 ** k) * layer(k, x) for k in range(1, layers + 1))


def topologies(n):
    """All lists of open sets on n places. A set is a number whose bits are the places."""
    whole = 2 ** n - 1
    inner = range(1, whole)
    for size in range(len(inner) + 1):
        for some in combinations(inner, size):
            T = {0, whole, *some}
            if all(a | b in T and a & b in T for a, b in combinations(some, 2)):
                yield T


def regular(T, n):
    whole = 2 ** n - 1

    def closure(s):
        out = whole
        for t in T:
            if not (whole ^ t) & s ^ s:
                out &= whole ^ t
        return out
    points = all(whole ^ (1 << i) in T for i in range(n))
    return points and all(any(v >> i & 1 and not closure(v) & ~u for v in T) for u in T for i in range(n) if u >> i & 1)


if __name__ == '__main__':
    # the hermits: two different ones show the difference 1 on exactly two paintings, so the floor with the weight 1/2 gives 1/2
    doors = [F(j, 10) for j in range(1, 10)]
    for x in doors:
        assert sum(hermit(w, x) for w in doors) == 1                                # near a door one painting is not white
        for y in doors:
            shown = [abs(hermit(w, x) - hermit(w, y)) for w in doors]
            assert (sum(shown), max(shown)) == ((0, 0) if x == y else (2, 1))
    # the floors of Long Street: over a house at most two rugs of a floor, near a house at most three, on all floors together no end
    for n in range(1, 7):
        for j in range(-90, 91):
            x, room = F(j, 97), F(1, 2 ** (n + 1))
            rugs = [rug(n, k) for k in range(-200, 200)]
            assert 1 <= sum(a < x < b for a, b in rugs) <= 2
            assert sum(a < x + room and x - room < b for a, b in rugs) <= 3
    # one distance with numbers
    x, y = F('0.3'), F('0.4')
    assert [float(greatest(n, x, y)) for n in range(1, 6)] == [.2, .4, .6, .8, .8]
    assert [float(greatest(n, x, y) / 2 ** n) for n in range(1, 6)] == [.1, .1, .075, .05, .025]
    assert distance(x, y, 5) == F('0.35') and F(1, 32) == F('0.03125') and F('0.35') <= distance(x, y, 25) <= F('0.35') + F(1, 32)
    assert [float(shade(3, k, x)) for k in (2, 3, 4)] == [.6, .4, 0] and [float(shade(3, k, y)) for k in (2, 3, 4)] == [0, .8, .2]
    # it keeps the promise of the detour, and different houses have a distance greater than 0
    some = [F(j, 13) for j in range(-6, 14, 2)]
    for a in some:
        for b in some:
            assert distance(a, b, 6) == distance(b, a, 6) and (distance(a, b, 6) > 0) == (a != b)
            assert all(distance(a, c, 6) <= distance(a, b, 6) + distance(b, c, 6) for c in some)
    # Victor's stack for the rug (1, 4) is white outside the rug and at no place on it
    assert [layer(1, v) for v in (1, 2, 3, 4)] == [0, 1, 1, 0] and stack(F(3, 2)) > F(3, 4) - F(1, 2 ** 20)
    assert all((stack(F(j, 50)) > 0) == (1 < F(j, 50) < 4) for j in range(0, 260))
    # A_n joins the rugs of floor n that lie in (1, 4) with both ends, and sheet n is black exactly there
    for n in range(1, 6):
        inside = [rug(n, k) for k in range(2 ** (n + 2) + 1) if 1 < rug(n, k)[0] and rug(n, k)[1] < 4]
        assert (min(inside)[0], max(inside)[1]) == (1 + F(1, 2 ** n), 4 - F(1, 2 ** n))
        assert all((layer(n, F(j, 64)) == 1) == any(a <= F(j, 64) <= b for a, b in inside) for j in range(320))
    # the way back: two places on a rug inside a ball of radius 1/n are nearer than 2/n; for the room 0.1 floor 21 is the first good one
    assert min(n for n in range(1, 99) if F(2, n) < F(1, 10)) == 21
    # in a finite city one floor is enough for each list, so only "regular" decides: exactly one of 29 lists has a ruler
    for n, count in ((2, 4), (3, 29)):
        lists = list(topologies(n))
        assert len(lists) == count and [len(T) for T in lists if regular(T, n)] == [2 ** n]
    # that the plan works for each regular space with such a basis, and the way back, are thm:metz-nagata-smirnov and prop:metz-metric-basis;
    # Bing's floors are thm:metz-bing, a ruler at each door is thm:metz-smirnov, the long street without a ruler is prop:metz-long-line
    print('ok')
