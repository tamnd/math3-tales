"""The numbers of tale 13.3: the rods 1 1 and 1 1.01, a moth of one hundredth, and the plate 1 1 over 1 -1.

All numbers are fractions. The ruler is the largest entry, so the size of a plate is its largest row sum.
"""
from fractions import Fraction as F
from itertools import product

C = F(1, 100)
WIDE = F(3, 10)  # the hundredth as it is drawn in Figure 2
A = ((F(1), F(1)), (F(1), 1 + C))
G = ((F(1), F(1)), (F(1), F(-1)))
SMALL = ((C, F(0)), (F(0), C))
BIG = tuple(tuple(100 * a for a in r) for r in A)
I2 = ((1, 0), (0, 1))


def push(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def times(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)) for row in a)


def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def inverse(m):
    (a, b), (c, d) = m
    k = det(m)
    return ((d / k, -b / k), (-c / k, a / k))


def norm(m):
    return max(sum(map(abs, r)) for r in m)


def size(v):
    return max(map(abs, v))


def kappa(m):
    return norm(m) * norm(inverse(m))


def plus(a, b):
    return tuple(tuple(x + y for x, y in zip(r, s, strict=True)) for r, s in zip(a, b, strict=True))


READINGS = ((F(2), 2 + C), (F(2), F(2)), (F(2), 2 + C / 2), (F(2), 2 + 2 * C))
ANSWERS = [push(inverse(A), b) for b in READINGS]
D = F(1, 201)
NEAREST = ((-D, F(0)), (D, F(0)))  # the smallest change that takes away the inverse
SHIFT = ((F(0), F(0)), (C / 2, F(0)))  # with this change the answer (2, 0) is exact

if __name__ == '__main__':
    assert ANSWERS == [(1, 1), (2, 0), (F(3, 2), F(1, 2)), (0, 2)]
    for b, x in zip(READINGS, ANSWERS, strict=True):
        assert push(A, x) == b and x[1] == 100 * (b[1] - b[0])
    # the other plate: the moth moves the answer by half a hundredth
    assert push(G, (1, 1)) == (2, 0) and push(inverse(G), (2, -C)) == (1 - C / 2, 1 + C / 2)
    # the four plates of the table
    assert inverse(A) == ((101, -100), (-100, 100)) and times(A, inverse(A)) == I2
    assert (norm(A), norm(inverse(A)), kappa(A), det(A)) == (F(201, 100), 201, F(40401, 100), C)
    assert (norm(G), norm(inverse(G)), kappa(G), det(G)) == (2, 1, 2, -2)
    assert (norm(SMALL), norm(inverse(SMALL)), kappa(SMALL), det(SMALL)) == (C, 100, 1, F(1, 10000))
    assert (norm(BIG), norm(inverse(BIG)), kappa(BIG), det(BIG)) == (201, F(201, 100), F(40401, 100), 100)
    # the bound for a wrong reading, and what really happens
    change = C / size(READINGS[0])
    assert change == F(1, 201) and kappa(A) * change == F(201, 100)
    assert size((ANSWERS[1][0] - 1, ANSWERS[1][1] - 1)) == 1
    assert kappa(G) * (C / 2) == C
    grid = [F(k, 7) for k in range(-7, 8)]
    for m in (A, G):
        for x in product(grid, repeat=2):
            for e in ((C, 0), (0, C), (C, -C), (C, C)):
                if size(x):
                    b = push(m, x)
                    d = push(inverse(m), e)
                    assert size(d) * size(b) <= kappa(m) * size(e) * size(x)
    # the direction that the plate hardly notices
    assert push(A, (1, -1)) == (0, -C) and push(A, (1, 1)) == (2, 2 + C) and push(G, (1, -1)) == (0, 2)
    # the nearest plate without inverse
    N = plus(A, NEAREST)
    assert N == ((F(200, 201), 1), (F(202, 201), 1 + C)) and det(N) == 0 and norm(NEAREST) == F(1, 201) == 1 / norm(inverse(A))
    assert norm(NEAREST) / norm(A) == 1 / kappa(A)
    assert push(A, (1, -F(200, 201))) == (F(1, 201), F(-1, 201)) and push(N, (1, -F(200, 201))) == (0, 0)
    steps = [F(k, 5) * D * F(99, 100) for k in range(-5, 6)]
    for a, b, c, d in product(steps, repeat=4):  # a smaller change never takes the inverse away
        E = ((a, b), (c, d))
        if norm(E) < D:
            assert det(plus(A, E)) != 0
    # residual and backward error of the answer (2, 0)
    assert tuple(b - a for a, b in zip(push(A, (2, 0)), READINGS[0], strict=True)) == (0, C)
    assert push(plus(A, SHIFT), (2, 0)) == READINGS[0] and norm(SHIFT) == F(1, 200) == C / size((2, 0))
    # the smallest E with E y = r has one column, r divided by the largest entry of y; it also gives the nearest plate without inverse
    for m in (A, G, SMALL, ((F(1), F(2)), (F(2), F(3)))):
        v = max(product((F(1), F(-1)), repeat=2), key=lambda v, m=m: size(push(inverse(m), v)))
        y = push(inverse(m), v)
        j = max((0, 1), key=lambda j, y=y: abs(y[j]))
        E = tuple(tuple(-v[i] / y[j] if k == j else F(0) for k in (0, 1)) for i in (0, 1))
        assert push(E, y) == (-v[0], -v[1]) and det(plus(m, E)) == 0 and norm(E) == 1 / norm(inverse(m))
    # the picture with 0.3 in place of 0.01 has the same two crossings
    W = ((F(1), F(1)), (F(1), 1 + WIDE))
    assert push(W, (1, 1)) == (2, 2 + WIDE) and push(W, (2, 0)) == (2, 2)
    # the complete bound, for a change of the plate and of the readings together
    for a, b, c, d in product([-F(1, 1000), 0, F(1, 1000)], repeat=4):
        E = ((a, b), (c, d))
        for e in ((0, C), (C / 10, -C / 10), (0, 0)):
            y = push(inverse(plus(A, E)), (2 + e[0], 2 + C + e[1]))
            rel, k = size((y[0] - 1, y[1] - 1)), kappa(A)
            q = 1 - k * norm(E) / norm(A)
            assert q > 0 and rel * q <= k * (norm(E) / norm(A) + size(e) / (2 + C))
    # the puzzles
    P = ((F(1), F(2)), (F(2), F(3)))
    assert inverse(P) == ((-3, 2), (2, -1)) and kappa(P) == 25 and push(P, (1, 1)) == (3, 5) and push(inverse(P), (0, C)) == (2 * C, -C)
    assert 25 * C / 5 == F(5, 100)
    print('ok')
