"""The numbers of A1 13.3: the umbrella machine, four rooms, two players, and the way back."""
from math import atan2, degrees, hypot, isclose, sqrt

A = ((3, 0), (4, 5))
M = ((3, 0), (4, 0))                    # the machine that eats umbrellas
B = ((1, 1), (0, 1), (1, 0))
S1, S2 = sqrt(45), sqrt(5)
r2, r10 = sqrt(2), sqrt(10)
V1, V2, U1, U2 = (1 / r2, 1 / r2), (-1 / r2, 1 / r2), (1 / r10, 3 / r10), (-3 / r10, 1 / r10)


def go(m, p):
    return tuple(sum(a * x for a, x in zip(row, p, strict=True)) for row in m)


def dot(p, q):
    return sum(a * b for a, b in zip(p, q, strict=True))


def mul(p, q):
    return tuple(tuple(dot(row, col) for col in zip(*q, strict=True)) for row in p)


def flip(m):
    return tuple(zip(*m, strict=True))


def piece(s, u, v):
    """The table of rank one that measures along v, multiplies by s and sends along u."""
    return tuple(tuple(s * a * b for b in v) for a in u)


def values(m):
    (a, b), (_, d) = mul(flip(m), m)
    r = sqrt((a - d) ** 2 + 4 * b * b)
    return sqrt((a + d + r) / 2), sqrt(max(0.0, (a + d - r) / 2))


P1, P2 = piece(S1, U1, V1), piece(S2, U2, V2)
OUT1, OUT2 = go(P1, (1, 0)), go(P2, (1, 0))     # what the two players make of (1, 0)
BACK = ((1 / 3, 0), (-4 / 15, 1 / 5))

if __name__ == '__main__':
    # the umbrella machine: what stands upright is lost, all that comes out is on the line of (3, 4)
    assert go(M, (1, 0)) == (3, 4) and go(M, (0, 1)) == (0, 0)
    assert go(M, (1, 1)) == go(M, (1, 3)) == (3, 4)
    assert mul(flip(M), M) == ((25, 0), (0, 0)) and values(M) == (5, 0)
    assert round(degrees(atan2(4, 3)), 1) == 53.1 and dot((3, 4), (-4, 3)) == 0
    assert go(flip(M), (-4, 3)) == (0, 0)
    # four numbers that are not 0, and only one good direction
    assert values(((1, 1), (1, 1))) == (2, 0)
    # the sculptor's machine never sends anything along (1, -1, -1)
    assert all(dot((1, -1, -1), go(B, p)) == 0 for p in ((1, 0), (0, 1), (2, -5)))
    # the two players
    assert [round(x, 10) for r in P1 for x in r] == [1.5, 1.5, 4.5, 4.5]
    assert [round(x, 10) for r in P2 for x in r] == [1.5, -1.5, -.5, .5]
    assert all(isclose(P1[i][j] + P2[i][j], A[i][j], abs_tol=1e-12) for i in (0, 1) for j in (0, 1))
    assert isclose(S1, 3 * S2)
    assert (round(V1[0], 3), round(S1, 3), round(S1 * V1[0], 3), round(.707 * 6.708, 3)) == (.707, 6.708, 4.743, 4.743)
    assert (round(V2[0], 3), round(S2, 3), round(S2 * V2[0], 3), round(.707 * 2.236, 3)) == (-.707, 2.236, -1.581, 1.581)
    assert all(isclose(a, b) for a, b in zip(OUT1 + OUT2, (1.5, 4.5, 1.5, -.5), strict=True))
    # one plate, number by number
    assert (round(U1[0], 3), round(U1[1], 3), round(U2[0], 3), round(U2[1], 3)) == (.316, .949, -.949, .316)
    assert (round(4.743 * .316, 1), round(4.743 * .949, 1), round(-1.581 * -.949, 1), round(-1.581 * .316, 1)) == (1.5, 4.5, 1.5, -.5)
    assert go(((1, 1), (1, 1)), (1, 1)) == (2, 2) and go(((1, 1), (1, 1)), (1, -1)) == (0, 0)
    # area
    assert isclose(S1 * S2, 15) and 3 * 5 - 0 * 4 == 15
    assert values(((1000, 1000), (1000, 1000))) == (2000, 0)
    assert isclose(6.71 * 2.24, 15, abs_tol=.04)
    # the way back
    assert all(isclose(x, y, abs_tol=1e-12) for r, s in zip(mul(BACK, A), ((1, 0), (0, 1)), strict=True) for x, y in zip(r, s, strict=True))
    assert (round(1 / S1, 2), round(1 / S2, 2)) == (.15, .45)
    b1, b2 = values(BACK)
    assert isclose(b1, 1 / S2) and isclose(b2, 1 / S1)
    # twice through the machine is less than 6.71 times 6.71
    assert mul(A, A) == ((9, 0), (32, 25)) and round(S1 * S1) == 45
    assert round(values(mul(A, A))[0], 1) == 41.2
    # think about it
    assert 4 * 2 * .5 == 4 and hypot(3, 4) == 5
    assert values(((0, 3), (0, 0))) == (3, 0) and go(((0, 3), (0, 0)), (1, 0)) == (0, 0) and go(((0, 3), (0, 0)), (0, 1)) == (3, 0)
