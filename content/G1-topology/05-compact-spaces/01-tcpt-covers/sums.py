"""The numbers of G1 5.1: rugs on a string, streets of houses, and the pieces that stay bare. The theorem of Heine and Borel itself is tcpt-thm-heine-borel."""
from fractions import Fraction as F
from itertools import chain, combinations

SEVEN = [(-.06, .36), (.08, .24), (.18, .50), (.28, .74), (.40, .62), (.66, 1.06), (.80, .95)]
KEPT = [0, 3, 5]
MISSED = (2, 5, 6)


def rug(n):
    """Rug number n of Oliver, an open interval on the string without its ends."""
    return F(1, n + 1), F(1)


def bare(intervals, lo=F(0), hi=F(1), ends=True):
    """The parts of [lo, hi] (or of (lo, hi)) that finitely many open intervals leave bare: a list of closed pieces [a, b], maybe with a = b."""
    out, at = [], lo
    for a, b in sorted(intervals):
        if a >= at and (a > at or ends or at > lo):
            out.append((at, a))
        at = max(at, b)
    if at < hi or (at == hi and ends):
        out.append((at, hi))
    return [(a, b) for a, b in out if a <= hi]


def subsets(xs):
    return [frozenset(c) for c in chain.from_iterable(combinations(xs, k) for k in range(len(xs) + 1))]


if __name__ == '__main__':
    # picture 1: seven rugs cover [0, 1], and three of them do
    exact = [(F(str(a)), F(str(b))) for a, b in SEVEN]
    assert bare(exact) == [] and bare([exact[i] for i in KEPT]) == [] and len(SEVEN) - len(KEPT) == 4
    # the endless line: the longest rug (-n, n) of any few leaves n bare
    assert all(not (-n < 1000 < n) for n in range(1, 1001)) and -1001 < 1000 < 1001
    # the thousand rugs: each point is covered, and a few leave (0, 1/(n+1)] bare
    assert rug(3)[0] < F(3, 10) and rug(100)[0] < F(1, 100) and all(rug(n)[0] > rug(n + 1)[0] for n in range(1, 2000))
    assert [float(100 * rug(n)[0]) for n in (1, 9, 99)] == [50, 10, 1] and .99 < 1000 * rug(1000)[0] < 1
    for keep in ([1], [4, 17, 60], [1, 9, 99], range(1, 1001)):
        assert bare([rug(n) for n in keep], ends=False)[0] == (0, F(1, max(keep) + 1))
    # the ends come back: a rug over 0 that reaches to e needs rug number n with 1/(n+1) < e
    for e, n in ((F(1, 50), 50), (F(1, 10**6), 10**6)):
        assert rug(n)[0] < e and bare([(F(-1), e), rug(n), (F(9, 10), F(2))]) == [] and rug(n - 1)[0] == e
    # three houses have 8 possible rugs; every cover of a finite space from any topology is finite already
    assert len(subsets(range(3))) == 8
    # the street with rugs that miss finitely many houses, tested on the first 60 houses: one rug and one more for each missed house
    street = set(range(1, 61))
    large = street - set(MISSED)
    more = [street - {h + 1, h + 2} for h in MISSED]
    assert all(h in r for h, r in zip(MISSED, more, strict=True)) and set().union(large, *more) == street
    # the rugs with a hem on the left: [0, 1/2), [0, 2/3), [0, 3/4) ... leave a piece next to 1 bare
    hems = [F(n, n + 1) for n in range(1, 400)]
    assert hems[:3] == [F(1, 2), F(2, 3), F(3, 4)] and max(hems) < 1 and hems == sorted(hems)
    # the closed pieces (0, 1/(n+1)]: finitely many have a common point, all of them have none, and with 0 they have the point 0
    assert min(rug(n)[0] for n in range(1, 500)) == F(1, 500) and all(any(rug(n)[0] < p for n in range(1, 2000)) for p in (F(1, 3), F(1, 1000)))
    # the third puzzle: rugs of the points more than 1/(n+1) from 1/2
    assert all(any(abs(p - F(1, 2)) > F(1, n + 1) for n in range(1, 1100)) for p in (F(0), F(499, 1000), F(501, 1000), F(1)))
    print('ok')
