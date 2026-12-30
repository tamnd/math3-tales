"""The numbers of A1 10.7: a signpost, two mirrors and a staircase of zeros."""
from fractions import Fraction as F
from math import acos, copysign, degrees, sqrt

POST = (3, 4)                                  # the signpost, seen from its nail
RIGHT, WRONG = (-2, 4), (8, 4)                 # the normals of the two mirrors
A = ((1, -4, -3), (2, 2, -1), (2, 3, 1))
FIRST = ((-3, -2, 1), (0, 3, 1), (0, 4, 3))    # after the first mirror
SECOND = ((-3, -2, 1), (0, -5, -3), (0, 0, 1))  # after the second mirror


def dot(u, v):
    total = 0
    for a, b in zip(u, v, strict=True):         # a plain loop: sum() has a correction of its own
        total += a * b
    return total


def mirror(v, x):
    """The image of x in the mirror with the normal v."""
    c = 2 * dot(v, x) / F(dot(v, v)) if all(isinstance(a, int | F) for a in (*v, *x)) else 2 * dot(v, x) / dot(v, v)
    return tuple(a - c * b for a, b in zip(x, v, strict=True))


def columns(m):
    return list(zip(*m, strict=True))


def fractions(n):
    """The n columns (1, 1/2, 1/3, ...), (1/2, 1/3, 1/4, ...) and so on."""
    return [[1 / (i + j + 1) for i in range(n)] for j in range(n)]


def straightened(bars, left=False):
    """The Gram-Schmidt process of tale 10.5, in the arithmetic of a computer.

    Each shadow is measured on the bar as it came, or, if left is true, on what is still left of it.
    """
    done = []
    for a in bars:
        u = list(a)
        for q in done:
            c = dot(q, u if left else a)
            u = [x - c * y for x, y in zip(u, q, strict=True)]
        size = sqrt(dot(u, u))
        done.append([x / size for x in u])
    return done


def mirrored(bars):
    """The columns of Q from mirrors, always the mirror that is far away."""
    n = len(bars)
    r, q = [list(b) for b in bars], [[float(i == j) for i in range(n)] for j in range(n)]
    for k in range(n - 1):
        x = r[k][k:]
        v = [x[0] + copysign(sqrt(dot(x, x)), x[0]), *x[1:]]
        for b in r + q:
            b[k:] = mirror(v, b[k:])
    return columns(q)


def worst(bars):
    """The angle in degrees of the two bars that are farthest from a right angle."""
    n = len(bars)
    return min(degrees(acos(min(1, abs(dot(bars[i], bars[j]))))) for i in range(n) for j in range(i))


if __name__ == '__main__':
    # the tower and the pebble of tale 10.4: once to the mirror, once more behind it
    v, x = (-1, 2), (4, 3)
    assert (dot(v, x), dot(v, v)) == (2, 5) and mirror(v, x) == (F(24, 5), F(7, 5)) and mirror(v, mirror(v, x)) == x
    assert tuple((a + b) / 2 for a, b in zip(x, mirror(v, x), strict=True)) == (F(22, 5), F(11, 5))
    assert mirror(v, (2, 1)) == (2, 1) and mirror(v, v) == (1, -2)
    # the two mirrors for the signpost
    assert mirror(RIGHT, POST) == (5, 0) and mirror(WRONG, POST) == (-5, 0) and dot(RIGHT, WRONG) == 0
    assert (dot(RIGHT, POST), dot(RIGHT, RIGHT)) == (10, 20)
    assert columns([mirror(RIGHT, e) for e in ((1, 0), (0, 1))]) == [(F(3, 5), F(4, 5)), (F(4, 5), F(-3, 5))]
    assert columns([mirror(WRONG, e) for e in ((1, 0), (0, 1))]) == [(F(-3, 5), F(-4, 5)), (F(-4, 5), F(3, 5))]
    # nearly level, with two decimals
    y = (5, .2)
    assert round(sqrt(dot(y, y)), 3) == 5.004 and round(sqrt(dot(y, y)), 2) == 5
    near, far = mirror((0, .2), y), mirror((10, .2), y)
    assert [round(a, 2) for a in near] == [5, -.2] and [round(a, 2) for a in far] == [-5, 0] and abs(far[1]) < .0001
    # the staircase
    v1, v2 = (4, 2, 2), (0, 8, 4)
    assert [mirror(v1, c) for c in columns(A)] == columns(FIRST) and [mirror(v2, c) for c in columns(FIRST)] == columns(SECOND)
    assert mirror(v1, mirror(v2, columns(SECOND)[1])) == columns(A)[1]
    assert dot((1, 2, 2), (1, 2, 2)) == 9
    # columns that are nearly dependent
    assert [round(worst(straightened(fractions(n)))) for n in (4, 6)] == [90, 90] and all(worst(straightened(fractions(n))) < 1 for n in (8, 10, 12))
    assert [round(worst(straightened(fractions(n), True))) for n in (4, 6, 8)] == [90, 90, 90] and 70 < worst(straightened(fractions(12), True)) < 80
    assert all(90 - worst(mirrored(fractions(n))) < 1e-12 for n in range(2, 13))
    # think about it
    assert mirror((-1, 1), (0, 1)) == (1, 0) and mirror((-8, 4), (-3, 4)) == (5, 0) and mirror((1, 1, 1), (1, 2, 3)) == (-3, -2, -1)
    print('ok')
