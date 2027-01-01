"""Sums for A2 11.6: a quarter turn with complex pushes, the plane of a complex eigenvector, conjugate pairs, other fields.

A complex number is a pair (real part, imaginary part) of whole numbers."""
import math
from fractions import Fraction as Q
from itertools import product

I = (0, 1)
TURN = ((0, -1), (1, 0))                # the quarter turn that the customer sent back
KEPT = ((1, 0), (0, -1))                # its complex push (1, -i)
PLATE = ((3, -4), (2, -1))
VALUE = (1, 2)                          # 1 + 2i
VECTOR = ((2, 0), (1, -1))              # (2, 1 - i)
ROOT = ((0, 2), (1, 0))                 # over the rational numbers
CLOCK = ((0, 1), (1, 1))                # over the clock with two hours


def mul(z, w):
    return z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0]


def conj(z):
    return z[0], -z[1]


def scale(z, u):
    return tuple(mul(z, w) for w in u)


def put(m, v):
    """A real plate on a real list."""
    return tuple(sum(a * b for a, b in zip(line, v, strict=True)) for line in m)


def rows(u):
    """The complex push as two real pushes: u = x + iy."""
    return tuple(w[0] for w in u), tuple(w[1] for w in u)


def work(m, u):
    """The real plate on a complex list, by complex calculation."""
    out = []
    for line in m:
        z = (0, 0)
        for a, w in zip(line, u, strict=True):
            p = mul((a, 0), w)
            z = z[0] + p[0], z[1] + p[1]
        out.append(z)
    return tuple(out)


def comb(a, v, b, w):
    return tuple(a * p + b * q for p, q in zip(v, w, strict=True))


def beats(m, u, n):
    out = [u]
    for _ in range(n):
        out.append(work(m, out[-1]))
    return out


X, Y = rows(VECTOR)
TX, TY = put(PLATE, X), put(PLATE, Y)
DIALS = beats(TURN, KEPT, 4)
ANGLE = math.degrees(math.atan2(VALUE[1], VALUE[0]))


def four(a, b):
    """The field with four elements: a + b w as pairs over the clock with two hours, and w^2 = w + 1."""
    return (a[0] * b[0] + a[1] * b[1]) % 2, (a[0] * b[1] + a[1] * b[0] + a[1] * b[1]) % 2


if __name__ == '__main__':
    # the quarter turn has no real eigenvalue: t^2 + 1, and its complex push is multiplied by i
    assert put(TURN, (1, 0)) == (0, 1) and put(TURN, (2, 1)) == (-1, 2)
    assert all(put(TURN, v)[0] * v[1] != put(TURN, v)[1] * v[0] for v in product(range(-4, 5), repeat=2) if any(v))
    assert work(TURN, KEPT) == scale(I, KEPT) == ((0, 1), (1, 0))
    # the same with two real rows
    x, y = rows(KEPT)
    assert (x, y) == ((1, 0), (0, -1)) and (put(TURN, x), put(TURN, y)) == ((0, 1), (1, 0)) == (comb(0, x, -1, y), x)
    # the machine works on one half and i on the other, so the order does not matter
    for u in product(product((-1, 0, 2), repeat=2), repeat=2):
        assert work(TURN, scale(I, u)) == scale(I, work(TURN, u))
        a, b = rows(u)
        assert rows(work(PLATE, u)) == (put(PLATE, a), put(PLATE, b))
    assert DIALS == [((1, 0), (0, -1)), ((0, 1), (1, 0)), ((-1, 0), (0, 1)), ((0, -1), (-1, 0)), ((1, 0), (0, -1))]
    # the other plate: t^2 - 2t + 5
    a, b = VALUE
    assert PLATE[0][0] + PLATE[1][1] == 2 * a == 2 and 3 * -1 + 4 * 2 == a * a + b * b == 5
    assert work(PLATE, VECTOR) == scale(VALUE, VECTOR) == ((2, 4), (3, 1))
    assert (X, Y) == ((2, 1), (0, -1)) and (TX, TY) == ((2, 3), (4, 1))
    assert TX == comb(a, X, -b, Y) == comb(1, X, -2, Y) and TY == comb(b, X, a, Y) == comb(2, X, 1, Y)
    assert abs(math.hypot(1, 2) - math.sqrt(5)) < 1e-12 and round(math.sqrt(5), 2) == 2.24 and round(ANGLE, 1) == 63.4
    # in the rods x and y: lengths times root of 5, and every angle turned by the same amount with the clock
    for p, q in product(range(-3, 4), repeat=2):
        new = p * 1 + q * 2, p * -2 + q * 1          # coordinates of T(px + qy)
        assert comb(new[0], X, new[1], Y) == put(PLATE, comb(p, X, q, Y))
        assert new[0] ** 2 + new[1] ** 2 == 5 * (p * p + q * q)
    # the mirror
    u = tuple(conj(w) for w in VECTOR)
    assert u == ((2, 0), (1, 1)) and work(PLATE, u) == scale(conj(VALUE), u)
    # root of 2: pairs p + q r with r^2 = 2; (r, 1) goes to r (r, 1)
    assert (0 * 1 + 2 * 1, 1) == (2, 1) and not any(Q(p, q) ** 2 == 2 for p in range(1, 60) for q in range(1, 60))
    # the clock with two hours: no eigenvalue there, and w in the field of four; (1, w) goes to (w, 1 + w) = w (1, w)
    assert all((t * t - t - 1) % 2 for t in (0, 1))
    one, w = (1, 0), (0, 1)
    assert four(w, one) == w and four(w, w) == (1, 1)
    # C with C over the reals has four squares, over C one
    assert 2 * 2 == 4
    # think about it: 0 -4 over 1 0 has 2i with (2i, 1)
    M = ((0, -4), (1, 0))
    assert work(M, ((0, 2), (1, 0))) == scale((0, 2), ((0, 2), (1, 0))) == ((-4, 0), (0, 2))
    assert rows(((0, 2), (1, 0))) == ((0, 1), (2, 0)) and put(M, (0, 1)) == (-4, 0) and put(M, (2, 0)) == (0, 2)
    print('ok')
