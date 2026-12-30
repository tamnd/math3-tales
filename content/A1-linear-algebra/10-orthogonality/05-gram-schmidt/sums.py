"""The numbers of A1 10.5: slanted bars in the workshop of William, and the receipts for what they gave away."""
from fractions import Fraction as F
from math import acos, degrees, isclose, sqrt

A1, A2, U2 = (2, 1), (1, 3), (-1, 2)            # two bars in the plane, and the second one when it is straight
ONE, TWO, THREE, FOUR = (1, 1, 0), (0, 1, 1), (1, 0, 1), (1, 2, 1)
H = F(1, 2)
NEW2, NEW3, BAD3 = (-H, H, 1), (F(2, 3), F(-2, 3), F(2, 3)), (H, -1, H)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def less(u, c, v):
    return tuple(a - c * b for a, b in zip(u, v, strict=True))


def share(u, v):
    """How many times v is the shadow of u on v."""
    return F(dot(u, v), dot(v, v))


def angle(u, v):
    return degrees(acos(dot(u, v) / sqrt(dot(u, u) * dot(v, v))))


if __name__ == '__main__':
    # the pair in the plane, in both orders
    assert (dot(A1, A2), dot(A1, A1), share(A2, A1)) == (5, 5, 1) and less(A2, 1, A1) == U2 and dot(U2, A1) == 0
    assert share(A1, A2) == H and less(A1, H, A2) == (F(3, 2), -H) and dot((F(3, 2), -H), A2) == 0
    assert (3, 4) == tuple(a + b for a, b in zip(A1, A2, strict=True)) == tuple(2 * a + b for a, b in zip(A1, U2, strict=True))
    # the three bars in space
    assert dot(ONE, TWO) == dot(ONE, THREE) == dot(TWO, THREE) == 1 and all(round(angle(u, v)) == 60 for u, v in ((ONE, TWO), (ONE, THREE), (TWO, THREE)))
    assert share(TWO, ONE) == H and less(TWO, H, ONE) == NEW2 and dot(NEW2, NEW2) == F(3, 2)
    assert share(THREE, ONE) == H == share(THREE, TWO) and less(less(THREE, H, ONE), H, TWO) == BAD3 and dot(BAD3, ONE) == -H
    assert round(angle(BAD3, ONE)) == 107
    assert dot(THREE, NEW2) == H and share(THREE, NEW2) == F(1, 3) and less(less(THREE, H, ONE), F(1, 3), NEW2) == NEW3
    assert dot(NEW3, ONE) == dot(NEW3, NEW2) == dot(ONE, NEW2) == 0
    assert dot(BAD3, NEW2) == -F(1, 4)
    # the roof of the shed, and the sparrow once more
    beam, sparrow = NEW2, (2, 2, 3)
    assert beam == (-H, H, 1) and (share(sparrow, ONE), share(sparrow, beam)) == (2, 2)
    assert tuple(2 * a + 2 * b for a, b in zip(ONE, beam, strict=True)) == (1, 3, 2) == tuple(a + 2 * b for a, b in zip(ONE, TWO, strict=True))
    # the fourth bar vanishes
    assert FOUR == tuple(a + b for a, b in zip(ONE, TWO, strict=True))
    assert (share(FOUR, ONE), share(FOUR, NEW2)) == (F(3, 2), 1) and less(less(FOUR, F(3, 2), ONE), 1, NEW2) == (0, 0, 0)
    # a bar nearly on the first one: an error of 0.01 turns the rest by 45 degrees
    assert less((1, F(1, 100)), 1, (1, 0)) == (0, F(1, 100)) and round(angle((.01, .01), (0, .01))) == 45
    # A = QR for the pair, and a system solved with it
    r5 = sqrt(5)
    q, r = ((2 / r5, -1 / r5), (1 / r5, 2 / r5)), ((r5, r5), (0, r5))
    qr = [[sum(q[i][k] * r[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    assert all(isclose(qr[i][j], ((2, 1), (1, 3))[i][j]) for i in (0, 1) for j in (0, 1))
    b = tuple(1 * a + 2 * c for a, c in zip(A1, A2, strict=True))
    qb = [sum(q[k][j] * b[k] for k in (0, 1)) for j in (0, 1)]
    assert b == (4, 7) and isclose(qb[0], 3 * r5) and isclose(qb[1], 2 * r5)
    # think about it
    assert share((1, 7), (1, 1)) == 4 and less((1, 7), 4, (1, 1)) == (-3, 3)
    assert less((3, 6), share((3, 6), (1, 2)), (1, 2)) == (0, 0)
    ones, four = (1, 1, 1, 1), (1, 2, 3, 4)
    assert share(four, ones) == F(5, 2) and less(four, F(5, 2), ones) == (-F(3, 2), -H, H, F(3, 2))
    print('ok')
