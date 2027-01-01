"""The numbers of D11 8.6: how many patterns of boards of two squares a corridor of three rows has.

A square is (row, column), both from 1. A pattern is a sorted tuple of boards, and a board is a pair of squares."""
from datetime import date


def floor(a, b):
    return [(r, c) for r in range(1, a + 1) for c in range(1, b + 1)]


def patterns(free):
    """All coverings of a set of squares by boards of two squares, column by column. Goes through all cases."""
    free = frozenset(free)
    if not free:
        return [()]
    r, c = min(free, key=lambda q: (q[1], q[0]))
    out = []
    for other in ((r + 1, c), (r, c + 1)):
        if other in free:
            out += [(((r, c), other), *rest) for rest in patterns(free - {(r, c), other})]
    return out


def crossing(pattern, c):
    """The rows in which a board lies over the line after column c."""
    return [p[0] for p, q in pattern if p[1] == c and q[1] == c + 1]


def count(a, b):
    """Number of coverings of a x b, by going along the edge square by square and remembering only the edge."""
    ways = {0: 1}
    for _ in range(b):
        for r in range(a):
            new = {}
            for edge, n in ways.items():
                if edge >> r & 1:
                    steps = [edge & ~(1 << r)]
                else:
                    steps = [edge | 1 << r] + ([edge | 1 << (r + 1)] if r + 1 < a and not edge >> (r + 1) & 1 else [])
                for e in steps:
                    new[e] = new.get(e, 0) + n
            ways = new
    return ways.get(0, 0)


def full_and_broken(n):
    """f: patterns of the whole corridor of n columns. g: patterns without the upper left square."""
    f, g = {0: 1, 1: 0}, {0: 0, 1: 1, 2: 0}
    for k in range(2, n + 1):
        f[k] = f[k - 2] + 2 * g[k - 1]
        g[k + 1] = f[k] + g[k - 1]
    return f, g


F, G = full_and_broken(12)
TWO = patterns(floor(3, 2))
FOUR = patterns(floor(3, 4))
CUT = [p for p in FOUR if not crossing(p, 2)]
OVER = [p for p in FOUR if crossing(p, 2)]

if __name__ == '__main__':
    assert len(TWO) == 3 and len(FOUR) == 11 and len(CUT) == 9 and [crossing(p, 2) for p in OVER] in ([[1, 2], [2, 3]], [[2, 3], [1, 2]])
    assert [F[n] for n in range(11)] == [1, 0, 3, 0, 11, 0, 41, 0, 153, 0, 571] and F[12] == 2131
    assert [G[n] for n in (1, 3, 5, 7)] == [1, 4, 15, 56]
    for n in range(1, 9):
        assert len(patterns(floor(3, n))) == F[n] == count(3, n)
        for corner in ((1, 1), (3, 1)):
            assert len(patterns([q for q in floor(3, n) if q != corner])) == G[n]
    assert all(F[n] == 4 * F[n - 2] - F[n - 4] for n in range(4, 13))
    # the two rules, seen on the patterns of length 4 and 6
    for n in (4, 6):
        first = [p for p in patterns(floor(3, n)) if len(crossing(p, 1)) == 3]
        assert len(first) == F[n - 2] and F[n] - len(first) == 2 * G[n - 1]
    assert 1 * 3 + 2 * 4 == 11 and 11 + 2 * 15 == 41 and 41 + 2 * 56 == 153 and 3 * 8 == 2 * 12
    assert (date(2027, 9, 30) - date(2027, 5, 1)).days + 1 == 153
    assert [len(patterns(floor(2, n))) for n in range(1, 7)] == [1, 2, 3, 5, 8, 13]
    assert count(8, 8) == 12988816 and 35000 < 12988816 / 365.25 < 36000
    assert (count(4, 4), count(4, 6), count(6, 6)) == (36, 281, 6728) and len(patterns(floor(4, 4))) == 36
    print('8.6: all sums are right')
