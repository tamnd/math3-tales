"""The numbers of tale 13.5: the heights of the plate 2 1 over 1 2 on the circle, and of the plate 2 1 0, 1 2 1, 0 1 2 on the sphere.

Heights at pushes with the entries 3/5 and 4/5 are exact. Roots of 2 are decimals, and each claim with them is also checked through a polynomial.
"""
import random
from fractions import Fraction as F
from math import cos, pi, sin, sqrt

A = ((2, 1), (1, 2))
B = ((2, 1, 0), (1, 2, 1), (0, 1, 2))
E = ((0, F(1, 10)), (F(1, 10), 0))
STEP = ((0, 1), (0, 0))
PUSHES = ((F(1), F(0)), (F(3, 5), F(4, 5)), (F(0), F(1)), (F(-3, 5), F(4, 5)), (F(-4, 5), F(3, 5)))
R2 = sqrt(2)
TOP, MID, LOW = 2 + R2, 2, 2 - R2
U1, U2, U3 = (.5, R2 / 2, .5), (R2 / 2, 0, -R2 / 2), (.5, -R2 / 2, .5)
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)


def push(m, v):
    return tuple(sum(a * x for a, x in zip(r, v, strict=True)) for r in m)


def dot(v, w):
    return sum(a * b for a, b in zip(v, w, strict=True))


def height(m, v):
    return dot(v, push(m, v))


def angle(t):
    """The height of A at the angle t, in degrees."""
    return height(A, (cos(t * pi / 180), sin(t * pi / 180)))


def ends(m, v, w):
    """The lowest and the highest height on the circle through the orthonormal v and w."""
    a, b, d = height(m, v), dot(v, push(m, w)), height(m, w)
    s = sqrt(((a - d) / 2) ** 2 + b * b)
    return (a + d) / 2 - s, (a + d) / 2 + s


PLANES = ((X, Y), (X, Z), (U1, U2), (U2, U3))
RANGES = [ends(B, *p) for p in PLANES]


def near(a, b):
    return abs(a - b) < 1e-9


if __name__ == '__main__':
    assert [height(A, v) for v in PUSHES] == [2, F(74, 25), 2, F(26, 25), F(26, 25)]
    assert F(74, 25) == F(296, 100) and F(26, 25) == F(104, 100)
    assert push(A, PUSHES[1]) == (2, F(11, 5)) and F(3, 5) * 2 + F(4, 5) * F(11, 5) == F(296, 100)
    assert all(dot(v, v) == 1 for v in PUSHES)
    # the two eigenvectors, and the height as a weighted average
    assert push(A, (1, 1)) == (3, 3) and push(A, (1, -1)) == (1, -1) and dot((1, 1), (1, -1)) == 0
    for x in range(-6, 7):
        for y in range(-6, 7):
            n = x * x + y * y
            if n:
                aa, bb = F((x + y) ** 2, 2 * n), F((x - y) ** 2, 2 * n)
                assert aa + bb == 1 and F(height(A, (x, y)), n) == 3 * aa + bb and 1 <= 3 * aa + bb <= 3
    aa, bb = F(7, 5) ** 2 / 2, F(-1, 5) ** 2 / 2
    assert (aa, bb) == (F(98, 100), F(2, 100)) and 3 * aa + bb == F(296, 100)
    assert near(angle(45), 3) and near(angle(135), 1) and near(angle(225), 3) and max(angle(t) for t in range(360)) <= 3 + 1e-12
    # the climb: each answer is the next push
    for v, w, h in (((1, 0), (2, 1), F(14, 5)), ((2, 1), (5, 4), F(122, 41))):
        assert push(A, v) == w and F(height(A, w), dot(w, w)) == h
    assert round(122 / 41, 2) == 2.98
    # length of an answer: the plate 3 0 over 4 5 of tale 13.1 and the height of its transpose times itself
    M, MM = ((3, 0), (4, 5)), ((25, 20), (20, 25))
    for x in range(-4, 5):
        for y in range(-4, 5):
            assert dot(push(M, (x, y)), push(M, (x, y))) == height(MM, (x, y))
    assert push(MM, (1, 1)) == (45, 45) and push(MM, (1, -1)) == (5, -5)
    # the plate without symmetry
    assert F(1, 2) == F(height(STEP, (1, 1)), 2) and height(STEP, (1, -1)) == -1
    assert max(height(STEP, (cos(t * pi / 180), sin(t * pi / 180))) for t in range(360)) < .5 + 1e-12
    # three dials: t^3 - 6t^2 + 10t - 4 = (t - 2)(t^2 - 4t + 2)
    for t in range(-4, 9):
        d = (t - 2) * ((t - 2) ** 2 - 1) - (t - 2)
        assert d == t ** 3 - 6 * t * t + 10 * t - 4 == (t - 2) * (t * t - 4 * t + 2)
    for lam, u in ((TOP, U1), (MID, U2), (LOW, U3)):
        assert near(dot(u, u), 1) and all(near(a, lam * b) for a, b in zip(push(B, u), u, strict=True))
    assert near(dot(U1, U2), 0) and near(dot(U1, U3), 0) and near(dot(U2, U3), 0)
    assert (round(TOP, 2), round(LOW, 2)) == (3.41, .59) and push(B, (1, 0, -1)) == (2, 0, -2)
    # planes: the lowest height is never above 2, the highest never below
    want = ((1, 3), (2, 2), (2, TOP), (LOW, 2))
    for (lo, hi), (a, b) in zip(RANGES, want, strict=True):
        assert near(lo, a) and near(hi, b)
    rng = random.Random(1305)

    def pair():
        v = [rng.gauss(0, 1) for _ in range(3)]
        w = [rng.gauss(0, 1) for _ in range(3)]
        n = sqrt(dot(v, v))
        v = [a / n for a in v]
        k = dot(v, w)
        w = [b - k * a for a, b in zip(v, w, strict=True)]
        n = sqrt(dot(w, w))
        return v, [b / n for b in w]

    for _ in range(20000):
        lo, hi = ends(B, *pair())
        assert lo <= 2 + 1e-9 and hi >= 2 - 1e-9
    # Weyl: the change 0 0.1 over 0.1 0 has the eigenvalues 0.1 and -0.1
    C = ((2, F(11, 10)), (F(11, 10), 2))
    assert push(C, (1, 1)) == (F(31, 10),) * 2 and push(C, (1, -1)) == (F(9, 10), F(-9, 10))
    assert push(E, (1, 1)) == (F(1, 10),) * 2 and push(E, (1, -1)) == (F(-1, 10), F(1, 10))
    for _ in range(5000):
        a, b, d = (rng.uniform(-1, 1) for _ in range(3))
        size = abs((a + d) / 2) + sqrt(((a - d) / 2) ** 2 + b * b)
        s, m = sqrt(((a - d) / 2) ** 2 + (1 + b) ** 2), 2 + (a + d) / 2
        assert abs(m + s - 3) <= size + 1e-9 and abs(m - s - 1) <= size + 1e-9
    G = ((F(1, 10), F(1, 10)), (F(1, 10), F(1, 10)))
    assert push(G, (1, 1)) == (F(1, 5), F(1, 5)) and push(((F(21, 10), F(11, 10)), (F(11, 10), F(21, 10))), (1, 1)) == (F(32, 10),) * 2
    # interlacing: 3.41, 2, 0.59 then 3, 1 then 2
    assert TOP > 3 > 2 > 1 > LOW and 3 > 2 > 1
    # the puzzles
    P = ((1, 2), (2, 1))
    assert push(P, (1, 1)) == (3, 3) and push(P, (1, -1)) == (-1, 1) and height(P, (F(3, 5), F(4, 5))) == F(73, 25) == F(292, 100)
    print('ok')
