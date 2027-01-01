"""The numbers of tale 13.4: the discs of the plate 10 1 1, 1 5 1, 0 1 1, an empty disc, and a grain of dust on a stair.

Entries are integers or fractions. Decimals are only used for roots that the tale prints rounded.
"""
import random
from cmath import exp, pi
from fractions import Fraction as F

A = ((10, 1, 1), (1, 5, 1), (0, 1, 1))
UNITS = (1, 1, 2)  # the third dial counts in pairs
SHAKE = ((1, -1), (2, -1))
STAIR = ((0, 1, 0), (0, 0, 1), (0, 0, 0))
DUST = F(1, 1000)
DUSTY = ((0, 1, 0), (0, 0, 1), (DUST, 0, 0))
ROOTS = ((11 - 89 ** .5) / 2, 5.0, (11 + 89 ** .5) / 2)
VECTOR = (-1, 4, 1)


def push(m, v):
    return tuple(sum(a * x for a, x in zip(r, v, strict=True)) for r in m)


def times(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(r, c, strict=True)) for c in zip(*b, strict=True)) for r in a)


def discs(m):
    """Centre and radius for each row."""
    return [(r[i], sum(abs(x) for j, x in enumerate(r) if j != i)) for i, r in enumerate(m)]


def columns(m):
    return discs(tuple(zip(*m, strict=True)))


def units(m, s):
    """The same plate when dial i counts in units of s[i]."""
    return tuple(tuple(F(m[i][j]) * s[j] / s[i] for j in range(len(m))) for i in range(len(m)))


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))


def poly(t):
    return t ** 3 - 16 * t ** 2 + 63 * t - 40


def minus(m, t):
    return [tuple(t * (i == j) - x for j, x in enumerate(r)) for i, r in enumerate(m)]


def shrunk(m, t):
    """The numbers off the diagonal times t."""
    return tuple(tuple(x if i == j else x * t for j, x in enumerate(r)) for i, r in enumerate(m))


def roots3(m):
    """The three real roots of the characteristic polynomial, by halving, if one lies in each disc."""
    out = []
    for c, r in sorted(discs(m)):
        lo, hi = c - r - 1e-9, c + r + 1e-9
        g = lambda t: det(minus(m, t))  # noqa: E731
        assert g(lo) * g(hi) <= 0
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if g(lo) * g(mid) > 0 else (lo, mid)
        out.append((lo + hi) / 2)
    return out


CIRCLE = [exp(2j * pi * k / 3) / 10 for k in range(3)]  # the three eigenvalues of the dusty stair

if __name__ == '__main__':
    assert discs(A) == [(10, 2), (5, 2), (1, 1)]
    for t in range(-20, 21):
        assert det(minus(A, t)) == poly(t) == (t - 5) * (t * t - 11 * t + 8)
    assert [poly(t) for t in (0, 2, 3, 7, 8, 12)] == [-40, 30, 32, -40, -48, 140]
    assert [round(x, 2) for x in ROOTS] == [.78, 5, 10.22] and all(abs(poly(x)) < 1e-9 for x in ROOTS)
    assert [d for d in (1, 2, 4, 5, 8, 10, 20, 40) if poly(d) == 0] == [5]
    # the loudest entry
    assert push(A, VECTOR) == tuple(5 * x for x in VECTOR) and 5 * 4 == -1 + 5 * 4 + 1
    # columns, and a new unit for the third dial
    assert columns(A) == [(10, 1), (5, 2), (1, 2)]
    B = units(A, UNITS)
    assert B == ((10, 1, 2), (1, 5, 2), (0, F(1, 2), 1)) and discs(B) == [(10, 3), (5, 3), (1, F(1, 2))]
    assert all(det(minus(B, t)) == poly(t) for t in range(5)) and det(A) == 40
    assert F(1, 2) < ROOTS[0] < 1.5 and 9 < ROOTS[2] < 11
    # the discs grow from points, and each keeps its eigenvalue
    for k in range(11):
        for x, (c, r) in zip(roots3(shrunk(A, k / 10)), sorted(discs(shrunk(A, k / 10))), strict=True):
            assert abs(x - c) <= r + 1e-9
    # the empty disc: i and -i
    assert discs(SHAKE) == [(1, 1), (-1, 2)] and times(SHAKE, SHAKE) == ((-1, 0), (0, -1))
    assert abs(1j - 1) > 1 and abs(1j + 1) < 2 and abs(-1j - 1) > 1 and abs(-1j + 1) < 2
    v = (1, 1 - 1j)
    assert push(SHAKE, v) == tuple(1j * x for x in v)
    # a chain of 1000 dials with 3 on the diagonal and -1 for each neighbour: the discs are in 1 to 5
    n = 1000
    rad = [(i > 0) + (i < n - 1) for i in range(n)]
    assert 3 - max(rad) == 1 and 3 + max(rad) == 5
    # the grain of dust
    assert times(STAIR, times(STAIR, STAIR)) == ((0,) * 3,) * 3
    assert times(DUSTY, times(DUSTY, DUSTY)) == ((DUST, 0, 0), (0, DUST, 0), (0, 0, DUST))
    assert all(det(minus(DUSTY, F(t))) == t ** 3 - DUST for t in range(-3, 4))
    w = (F(1), F(1, 10), F(1, 100))
    assert push(DUSTY, w) == tuple(x / 10 for x in w)
    for z in CIRCLE:
        assert abs(z ** 3 - .001) < 1e-15 and abs(abs(z) - .1) < 1e-15
    assert [(F(1, 10) ** k, F(1, 10) ** (3 * k)) for k in (1, 2, 3)] == [(F(1, 10), F(1, 10 ** 3)), (F(1, 100), F(1, 10 ** 6)), (F(1, 1000), F(1, 10 ** 9))]
    assert F(1, 10) ** 10 == F(1, 10 ** 10)
    # the same dust on a diagonal plate: 0, 0, 0 stays within a thousandth
    assert discs(((0, 0, 0), (0, 0, 0), (DUST, 0, 0))) == [(0, 0), (0, 0), (0, DUST)]
    # Bauer and Fike for the plate 1 1 over 0 1.1, with the largest row sum
    V, W, L = ((1, 1), (0, F(1, 10))), ((1, -10), (0, 10)), ((1, 0), (0, F(11, 10)))
    assert times(V, W) == ((1, 0), (0, 1)) and times(V, times(L, W)) == ((1, 1), (0, F(11, 10)))
    kappa = 2 * 11
    t = (2.1 ** 2 - 4 * (1.1 - .001)) ** .5  # a grain in the lower left corner
    assert round((2.1 + t) / 2 - 1.1, 3) == round(1 - (2.1 - t) / 2, 3) == .009 and kappa * DUST == F(22, 1000)
    rng = random.Random(1304)
    for _ in range(2000):
        e = [[rng.uniform(-1, 1) for _ in range(2)] for _ in range(2)]
        size = max(abs(a) + abs(b) for a, b in e)
        a, b, c, d = 1 + e[0][0], 1 + e[0][1], e[1][0], 1.1 + e[1][1]
        s = ((a - d) ** 2 + 4 * b * c + 0j) ** .5
        for mu in ((a + d + s) / 2, (a + d - s) / 2):
            assert min(abs(mu - 1), abs(mu - 1.1)) <= kappa * size + 1e-9
    # the puzzles
    P = ((4, 1, 0), (1, 0, 1), (0, 1, -4))
    assert discs(P) == [(4, 1), (0, 2), (-4, 1)]
    Q = ((3, 1, 1), (1, -4, 2), (0, 1, 2))
    assert discs(Q) == [(3, 2), (-4, 3), (2, 1)] and det(Q) == -31
    T = ((0, 1), (F(1, 10000), 0))
    assert times(T, T) == ((F(1, 10000), 0), (0, F(1, 10000))) and F(1, 100) ** 2 == F(1, 10000)
    print('ok')
