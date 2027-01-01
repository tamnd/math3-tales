"""The numbers of N2 16.6: the square, the cube, the bent piece, the disc from the tray, the twelve rods."""
from fractions import Fraction as F
from itertools import product
from math import cos, isclose, pi, sin

# The six sides unfolded: outward direction -> (corner of the side, right, up), chosen so that right x up points outward
NET = {
    (0, 1): ((1, 0, 0), (0, 1, 0), (0, 0, 1)), (1, 1): ((1, 1, 0), (-1, 0, 0), (0, 0, 1)), (0, 0): ((0, 1, 0), (0, -1, 0), (0, 0, 1)),
    (1, 0): ((0, 0, 0), (1, 0, 0), (0, 0, 1)), (2, 1): ((1, 0, 1), (0, 1, 0), (-1, 0, 0)), (2, 0): ((0, 0, 0), (0, 1, 0), (1, 0, 0)),
}


def add(a, b):
    return tuple(p + q for p, q in zip(a, b, strict=True))


def cross(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def walk(side):
    """The four rods of a side as (from, to), counterclockwise seen from outside."""
    a, u, v = NET[side]
    c = [a, add(a, u), add(add(a, u), v), add(a, v)]
    return [(c[k], c[(k + 1) % 4]) for k in range(4)]


def kept(sides):
    """The rods on which a walk is left over when the given sides are walked round."""
    count = {}
    for s in sides:
        for p, q in walk(s):
            key = min(p, q), max(p, q)
            count[key] = count.get(key, 0) + (1 if p < q else -1)
    return [k for k, n in count.items() if n]


RODS = sorted({(min(p, q), max(p, q)) for s in NET for p, q in walk(s)})


def mid(f, n=400):
    return sum(f((k + .5) / n) for k in range(n)) / n


if __name__ == '__main__':
    # square: x^2 y dy, and x y^2 dx with the minus
    assert isclose(mid(lambda y: mid(lambda x: 2 * x * y, 40), 40), .5) and isclose(mid(lambda y: y), .5)
    # a row with both ends kept: f = (1 + x) y, slope y in the direction of x
    assert all(F(2) * y - 1 * y == y for y in (F(1, 4), F(1, 2), F(3, 4)))
    assert isclose(-mid(lambda x: x), -.5)
    # the sign of each side, in the order of the directions left over, is (-1)^(i + a)
    e = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    for (i, a), (corner, u, v) in NET.items():
        out = cross(u, v)
        assert out == tuple((1 if a else -1) * q for q in e[i]) and corner[i] == a
        p, q = (e[j] for j in range(3) if j != i)
        sign = 1 if cross(p, q) == out else -1
        assert sign == (-1)**(i + 1 + a)
    # rods
    assert len(RODS) == 12 and sum(len(walk(s)) for s in NET) == 24 and not kept(NET)
    both = [q for s in NET for q in walk(s)]
    assert all((b, a) in both for a, b in both)
    assert sorted(len(kept(c)) for c in product(NET) if len(c) == 1) == [4] * 6
    assert len(kept([(0, 1), (1, 1), (2, 1)])) == 6
    # bent piece c(s, t) = (s, t, st) with z dx
    n = 200
    assert isclose(-mid(lambda s: mid(lambda t: s, n), n), -.5) and isclose(-mid(lambda s: s * 1), -.5)
    # disc by the tray: y dx + ... the area form x dy, d = dx ^ dy
    assert isclose(2 * pi * mid(lambda r: r), pi) and isclose(2 * pi * mid(lambda a: cos(2 * pi * a)**2), pi)
    assert isclose(2 * pi * mid(lambda a: sin(2 * pi * a)**2 + cos(2 * pi * a)**2), 2 * pi)
    # question 3: c(s, t) = (s, t, s^2), y dz
    assert isclose(mid(lambda s: 2 * s), 1)
    print('ok')
