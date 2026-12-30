"""The numbers of the workshop of A1 Chapter 11: a covered Sunday, two strands of spaghetti, a ruler with coins, and the puzzles."""
from fractions import Fraction as F
from math import cos, pi, radians, sin

HEIGHTS = [2, 3, 5, 5, 8]
COINS, FAR = [9, 12, 15, 18, 21], 26
ANGLES = (90, 30, 10, 5)
B = [[5, 10], [10, 30]]


def fit(ts, ys, d):
    """The least squares curve of degree d, by the normal equations in fractions."""
    n = d + 1
    m = [[sum(F(t) ** (i + j) for t in ts) for j in range(n)] + [sum(F(y) * F(t) ** i for t, y in zip(ts, ys, strict=True))] for i in range(n)]
    for i in range(n):
        p = next(r for r in range(i, n) if m[r][i])
        m[i], m[p] = m[p], m[i]
        m[i] = [x / m[i][i] for x in m[i]]
        for r in range(n):
            if r != i:
                m[r] = [x - m[r][i] * y for x, y in zip(m[r], m[i], strict=True)]
    return [row[n] for row in m]


def at(c, t):
    return sum(x * F(t) ** i for i, x in enumerate(c))


def squares(c, ts, ys):
    return sum((y - at(c, t)) ** 2 for t, y in zip(ts, ys, strict=True))


SEEN = [fit(range(4), HEIGHTS[:4], d) for d in range(4)]          # the curves that do not know the fifth Sunday
FORECAST = [at(c, 4) for c in SEEN]


def way(angle, push=3):
    """How far a crossing moves when one of the lines is pushed."""
    return push / sin(radians(angle))


if __name__ == '__main__':
    # the covered Sunday
    assert [squares(c, range(4), HEIGHTS[:4]) for c in SEEN] == [F(27, 4), F(7, 10), F(9, 20), 0]
    assert FORECAST == [F(15, 4), F(13, 2), F(21, 4), 0]
    assert [8 - f for f in FORECAST] == [F(17, 4), F(3, 2), F(11, 4), 8]
    # the spaghetti, in millimetres
    assert [round(way(a)) for a in ANGLES] == [3, 6, 17, 34]
    assert abs(sin(radians(30)) - .5) < 1e-12 and round(sin(radians(5)), 3) == .087
    # the ruler with coins
    assert F(sum(COINS), 5) == 15 == sorted(COINS)[2]
    assert F(sum(COINS[:4]) + FAR, 5) == 16 and sorted([*COINS[:4], FAR])[2] == 15
    assert sum(c - 16 for c in [*COINS[:4], FAR]) == 0 and [c - 16 for c in [*COINS[:4], FAR]] == [-7, -4, -1, 2, 10]
    assert F(80 + 15, 6) < 16                                       # a ruler as heavy as one coin votes for 15
    # puzzles
    three = (2, 4, 9)
    assert min(range(10), key=lambda x: sum((x - v) ** 2 for v in three)) == 5 and sum((5 - v) ** 2 for v in three) == 26
    assert min(range(10), key=lambda x: sum(abs(x - v) for v in three)) == 4 and sum(abs(4 - v) for v in three) == 7 and sum(abs(5 - v) for v in three) == 8
    ys = [1, 3, 4, 7]
    line = fit(range(4), ys, 1)
    assert line == [F(9, 10), F(19, 10)]
    rest = [y - at(line, t) for t, y in enumerate(ys)]
    assert rest == [F(1, 10), F(2, 10), F(-7, 10), F(4, 10)] and sum(rest) == 0 and sum(t * r for t, r in enumerate(rest)) == 0
    assert (4, sum(range(4)), sum(t * t for t in range(4)), sum(ys), sum(t * y for t, y in enumerate(ys))) == (4, 6, 14, 15, 32)
    old = fit(range(5), HEIGHTS, 1)
    assert at(old, 5) == F(88, 10) and fit(range(6), [*HEIGHTS, F(88, 10)], 1) == old
    assert fit(range(3), [1, -2, 1], 1) == [0, 0]
    q = (-3, -1, 1, 3)
    assert F(sum(ys), 4) == F(15, 4) and F(sum(a * b for a, b in zip(q, ys, strict=True)), sum(a * a for a in q)) == F(19, 20)
    assert F(4 * 10 + 12 + 13, 6) == F(65, 6) and round(65 / 6, 2) == 10.83
    e, d = F(1, 10), F(1, 1000)
    y = (e + d) / e
    assert y == 1 + d / e == F(101, 100) and (2 - y) + (1 + e) * y == 2 + e + d
    # eight places in a turn
    turn = [2 * pi * k / 8 for k in range(8)]
    shapes = [[1.0] * 8, [cos(4 * t) for t in turn]] + [[g(j * t) for t in turn] for j in (1, 2, 3) for g in (cos, sin)]
    for i, u in enumerate(shapes):
        assert all(abs(sum(a * b for a, b in zip(u, v, strict=True))) < 1e-12 for v in shapes[:i])
    assert len(shapes) == 8 and max(abs(sin(4 * t)) for t in turn) < 1e-12 and [round(v) for v in shapes[1]] == [1, -1] * 4
    # the next door
    a = [(1, t) for t in range(5)]
    assert [[sum(r[i] * r[j] for r in a) for j in (0, 1)] for i in (0, 1)] == B
    assert [sum(r) for r in B] == [15, 40]
    ax = [r[0] + r[1] for r in a]
    assert ax == [1, 2, 3, 4, 5] and sum(v * v for v in ax) == 55 == B[0][0] + B[0][1] + B[1][0] + B[1][1]
