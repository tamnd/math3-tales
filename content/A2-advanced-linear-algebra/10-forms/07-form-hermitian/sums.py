"""The sums of A2 10.7. A complex number is a pair of fractions: (real part, part with i)."""
from fractions import Fraction as F
from itertools import product


def c(a, b=0):
    return F(a), F(b)


def plus(z, w):
    return z[0] + w[0], z[1] + w[1]


def times(z, w):
    return z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0]


def mirror(z):
    return z[0], -z[1]


I, J, O = c(1), c(0, 1), c(0)
A = ((c(2), J), (c(0, -1), c(2)))
SWAP = ((O, J), (c(0, -1), O))
V1, V2 = (I, J), (I, c(0, -1))



def old(plate, u, v):
    total = O
    for j, k in product(range(len(u)), repeat=2):
        total = plus(total, times(times(u[j], plate[j][k]), v[k]))
    return total


def new(plate, u, v):
    return old(plate, tuple(map(mirror, u)), v)


def stretch(z, v):
    return tuple(times(z, w) for w in v)


def apply(plate, v):
    return tuple(plus(times(r[0], v[0]), times(r[1], v[1])) for r in plate)


def size(z):
    return z[0] ** 2 + z[1] ** 2


def change(plate, rods, left=mirror):
    """Left rods (mirrored or not) times the plate times the right rods."""
    return tuple(tuple(old(plate, tuple(map(left, u)), v) for v in rods) for u in rods)


ONES = (I, I)
TABLE = [(ONES, 4, 4), (stretch(J, ONES), -4, 4), (stretch(c(1, 1), ONES), 'i8', 8), (V1, 0, 2), (V2, 0, 6)]
FOUR = [(I, I), (J, I), (c(-1), I), (c(0, -1), I)]
ONE, TWO = c(3, 1), c(1, 1)

if __name__ == '__main__':
    for v, a, b in TABLE:
        assert old(A, v, v) == (c(0, 8) if a == 'i8' else c(a)) and new(A, v, v) == c(b)
    # The cross terms of (2, 1 + i).
    w = (c(2), c(1, 1))
    first, second = times(times(c(2), J), c(1, 1)), times(times(c(1, -1), c(0, -1)), c(2))
    assert first == c(-2, 2) and second == c(-2, -2) == mirror(first)
    assert 2 * size(w[0]) + 2 * size(w[1]) == 12 and new(A, w, w) == c(8)
    # The rules, tried on many small vectors.
    small = [c(a, b) for a, b in product((-2, -1, 0, 1, 2), repeat=2)]
    some = [(a, b) for a in small for b in small]
    for v in some:
        x, y = v
        assert new(A, v, v)[1] == 0
        half = plus(x, times(c(0, F(1, 2)), y))
        assert new(A, v, v)[0] == 2 * size(half) + F(3, 2) * size(y)
        assert new(A, v, v)[0] > 0 or v == (O, O)
        for z in (J, c(1, 1), c(2, -1)):
            assert new(A, stretch(z, v), stretch(z, v)) == c(size(z) * new(A, v, v)[0])
            assert old(A, stretch(z, v), stretch(z, v)) == times(times(z, z), old(A, v, v))
        for u in some[::37]:
            assert new(A, v, u) == mirror(new(A, u, v))
            assert new(A, stretch(J, u), v) == times(mirror(J), new(A, u, v))
    # The i comes back from four readings.
    got = [new(A, v, v)[0] for v in FOUR]
    assert got == [4, 6, 4, 2]
    total = O
    for z, g in zip((I, J, c(-1), c(0, -1)), got, strict=True):
        total = plus(total, times(z, c(g)))
    assert total == c(0, 4) and new(A, (I, O), (O, I)) == J and new(A, (O, I), (I, O)) == c(0, -1)
    # New rods, with the mirror and without it.
    assert apply(A, V2) == (c(3), c(0, -3)) and apply(A, V1) == V1
    assert change(A, (V1, V2)) == ((c(2), O), (O, c(6)))
    assert change(A, (V1, V2), left=lambda z: z) == ((O, c(6)), (c(2), O))
    square = ((I, O), (c(0, F(-1, 2)), I))
    assert change(A, square) == ((c(2), O), (O, c(F(3, 2))))
    # The plate without squares.
    assert new(SWAP, (I, O), (I, O)) == new(SWAP, (O, I), (O, I)) == new(SWAP, ONES, ONES) == O
    assert change(SWAP, (V1, V2)) == ((c(-2), O), (O, c(2)))
    # Two meters in one box.
    assert times(mirror(ONE), TWO) == c(4, 2)
    assert 3 * 1 + 1 * 1 == 4 and 3 * 1 - 1 * 1 == 2
    assert times(J, ONE) == c(-1, 3) and -1 * 1 + 3 * 1 == 2
    for a, b in product(small, repeat=2):
        h, t = times(mirror(a), b), times(J, a)
        assert h == c(a[0] * b[0] + a[1] * b[1], a[0] * b[1] - a[1] * b[0])
        assert h[1] == t[0] * b[0] + t[1] * b[1]
    # A state and the mean of two measured values, 1 and 3, each in half of the cases.
    assert new(A, (I, O), (I, O)) == c(2) and F(1, 2) * 1 + F(1, 2) * 3 == 2
    # The questions.
    q = ((c(1), c(0, 2)), (c(0, -2), c(1)))
    assert new(q, ONES, ONES) == c(2) and new(q, V1, V1) == c(-2) and new(q, V2, V2) == c(6)
    assert new(q, V1, V2) == O
    for v in some:
        assert new(q, v, v)[0] == size(plus(v[0], times(c(0, 2), v[1]))) - 3 * size(v[1])
    assert times(c(1, -2), c(3, 1)) == c(5, -5) and 1 * 3 + 2 * 1 == 5 and 1 * 1 - 2 * 3 == -5
    assert apply(q, V1) == stretch(c(-1), V1) and apply(q, V2) == stretch(c(3), V2)
    print('ok')
