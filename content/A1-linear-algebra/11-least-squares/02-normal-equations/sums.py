"""The numbers of A1 11.2: the cat, the basket, and the point of a plane that is right below the readings."""
from fractions import Fraction as F

A = [(1, 0), (0, 1), (1, 1)]  # one row for each weighing: the cat, the basket
B = [3, 4, 10]
STUCK = [9, 10, 8]  # the cat does not leave the basket


def dot(u, v):
    return sum(x * y for x, y in zip(u, v, strict=True))


def cols(a):
    return list(zip(*a, strict=True))


def gram(a):
    return [[dot(u, v) for v in cols(a)] for u in cols(a)]


def solve(m, r):
    (a, b), (c, d) = m
    det = a * d - b * c
    return F(r[0] * d - b * r[1], det), F(a * r[1] - c * r[0], det)


def fit(x, a=A):
    return [dot(row, x) for row in a]


def residual(x, b=B, a=A):
    return [v - w for v, w in zip(b, fit(x, a), strict=True)]


def area(x, b=B, a=A):
    return dot(residual(x, b, a), residual(x, b, a))


ATA, ATB = gram(A), [dot(c, B) for c in cols(A)]
BEST = solve(ATA, ATB)
NEAR = fit(BEST)
P3 = [[2, -1, 1], [-1, 2, 1], [1, 1, 2]]  # three times the projection matrix
OTHER = (3, 6)  # the answer of the point q in Figure 3

if __name__ == '__main__':
    assert ATA == [[2, 1], [1, 2]] and ATB == [13, 14]
    assert BEST == (4, 5) and NEAR == [4, 5, 9] and residual(BEST) == [-1, -1, 1] and area(BEST) == 3
    assert [(residual(x), area(x)) for x in ((3, 4), (3, 7), (6, 4))] == [([0, 0, 3], 9), ([0, -3, 0], 9), ([-3, 0, 0], 9)]
    assert all(dot(c, residual(BEST)) == 0 for c in cols(A))
    # Pythagoras for any other answer
    for c in range(8):
        for k in range(10):
            assert area((c, k)) == 3 + dot(fit((c - 4, k - 5)), fit((c - 4, k - 5)))
    # the projection matrix: the columns of A stay, the residual goes to 0, two times is the same as once
    assert [F(dot(r, B), 3) for r in P3] == NEAR and [F(dot(r, NEAR), 3) for r in P3] == NEAR
    assert [[dot(r, c) for c in cols(P3)] for r in P3] == [[3 * v for v in r] for r in P3] and cols(P3) == [tuple(r) for r in P3]
    assert all([F(dot(r, c), 3) for r in P3] == list(c) for c in cols(A))
    # the first column of the projection matrix, and x with the small matrix is the squared length of the fit
    c, k = F(2, 3), F(-1, 3)
    assert 2 * c + k == 1 and c + 2 * k == 0 and [c, k, c + k] == [F(v, 3) for v in P3[0]]
    assert all(c * (2 * c + k) + k * (c + 2 * k) == c * c + k * k + (c + k) ** 2 for c in range(-4, 5) for k in range(-4, 5))
    # the rod of 11.1, and the cat who stays in the basket
    assert F(10 + 12 + 11, 3) == 11
    same = [(1, 1)] * 3
    assert gram(same) == [[3, 3], [3, 3]] and dot((1, 1, 1), STUCK) == 27
    assert area((4, 5), STUCK, same) == area((8, 1), STUCK, same) == 2 < area((4, 4), STUCK, same)
    # think about it
    assert gram([*A, (1, 0)]) == [[3, 1], [1, 2]] and residual((3, 4), [3, 4, 7]) == [0, 0, 0]
    print('ok')
