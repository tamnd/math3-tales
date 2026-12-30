"""The numbers of A1 13.2: a turn, a stretch and a turn, for each machine."""
from math import atan2, cos, degrees, hypot, isclose, radians, sin, sqrt

A = ((3, 0), (4, 5))
B = ((1, 1), (0, 1), (1, 0))      # two numbers go in, three come out
SLANT = ((1, 2), (0, 1))
QUARTER = ((0, -1), (1, 0))
SWAP = ((0, 1), (1, 0))


def mul(p, q):
    return tuple(tuple(sum(a * b for a, b in zip(row, col, strict=True)) for col in zip(*q, strict=True)) for row in p)


def turn(degree):
    c, s = cos(radians(degree)), sin(radians(degree))
    return ((c, -s), (s, c))


def go(m, p):
    return tuple(sum(a * x for a, x in zip(row, p, strict=True)) for row in m)


def flip(m):
    return tuple(zip(*m, strict=True))


def close(p, q, tol=1e-9):
    return all(isclose(a, b, abs_tol=tol) for r, s in zip(p, q, strict=True) for a, b in zip(r, s, strict=True))


S = ((sqrt(45), 0), (0, sqrt(5)))
V = turn(45)
IN, OUT = 45, degrees(atan2(3, 1))        # the first machine turns back by IN, the last one turns by OUT
U = turn(OUT)
LAZY = mul(U, S)                          # Oliver's two machines, without the first
STEPS = {p: (p, go(flip(V), p), go(mul(S, flip(V)), p), go(A, p)) for p in ((1, 0), (0, 1), (1, 1))}

r2, r3, r6 = sqrt(2), sqrt(3), sqrt(6)
UB = ((2 / r6, 0, 1 / r3), (1 / r6, 1 / r2, -1 / r3), (1 / r6, -1 / r2, -1 / r3))
SB = ((r3, 0), (0, 1), (0, 0))

# the dials: first turn to the right, two stretches, last turn to the left
DIALS = {A: (45, sqrt(45), sqrt(5), OUT), SLANT: (67.5, 1 + r2, r2 - 1, 22.5), QUARTER: (0, 1, 1, 90), ((2, 0), (0, 0)): (0, 2, 0, 0)}

if __name__ == '__main__':
    assert close(mul(mul(U, S), flip(V)), A) and round(OUT, 1) == 71.6
    for m, (first, a, b, last) in DIALS.items():
        assert close(mul(mul(turn(last), ((a, 0), (0, b))), turn(-first)), m), m
    assert [round(x, 2) for x in DIALS[SLANT][1:3]] == [2.41, 0.41]
    show = {p: [tuple(round(x, 2) for x in q) for q in steps] for p, steps in STEPS.items()}
    assert show[1, 0] == [(1, 0), (.71, -.71), (4.74, -1.58), (3, 4)]
    assert show[0, 1] == [(0, 1), (.71, .71), (4.74, 1.58), (0, 5)]
    assert show[1, 1] == [(1, 1), (1.41, 0), (9.49, 0), (3, 9)]
    # the wrong biscuit: the same rim, because a turned circle is a circle, but other places
    assert [round(x, 2) for x in go(LAZY, (1, 0))] == [2.12, 6.36] and [round(x, 2) for x in go(LAZY, (0, 1))] == [-2.12, .71]
    assert close(mul(LAZY, flip(LAZY)), mul(A, flip(A)))      # equal ellipses
    # U and V from the cross: u = Av / sigma
    for k, s in ((0, sqrt(45)), (1, sqrt(5))):
        v = tuple(row[k] for row in V)
        assert all(isclose(x / s, row[k]) for x, row in zip(go(A, v), U, strict=True))
    assert [round(x, 2) for x in (*U[0], *U[1])] == [.32, -.95, .95, .32]
    assert [round(x, 2) for x in (*flip(V)[0], *flip(V)[1])] == [.71, .71, -.71, .71]
    # the wrong order
    assert not close(mul(mul(flip(V), S), U), A)
    # the machine with three numbers behind
    assert mul(flip(B), B) == ((2, 1), (1, 2)) and go(B, (1, 0)) == (1, 0, 1) and go(B, (0, 1)) == (1, 1, 0)
    assert close(mul(mul(UB, SB), flip(V)), B) and close(mul(flip(UB), UB), ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
    assert round(r3, 2) == 1.73
    after = go(mul(SB, flip(V)), (1, 1))
    assert [round(x, 2) for x in after] == [2.45, 0, 0] and go(B, (1, 1)) == (2, 1, 1) and round(sqrt(6), 2) == 2.45
    # signs go in pairs
    minus = ((-1, 0), (0, 1))
    assert close(mul(mul(mul(U, minus), S), flip(mul(V, minus))), A)
    # equal stretches leave a choice: turn by 90 is also 20 back and 110, and so on
    assert close(mul(turn(110), turn(-20)), QUARTER)
    # a mirror: 0 1 / 1 0 has the determinant -1 and pulls nothing
    assert SWAP[0][0] * SWAP[1][1] - SWAP[0][1] * SWAP[1][0] == -1 and close(mul(flip(SWAP), SWAP), ((1, 0), (0, 1)))
    # the calculator with eight places: 1 1 / 0 0.00001
    tiny = 1e-5
    top = 2 + tiny ** 2
    big = sqrt((top + sqrt(top * top - 4 * tiny ** 2)) / 2)
    assert round(1 + tiny ** 2, 8) == 1 and round(tiny / big, 6) == 0.000007
    # think about it
    assert hypot(*go(U, (3, 4))) - 5 < 1e-9
    assert close(mul(mul(QUARTER, ((3, 0), (0, 2))), ((1, 0), (0, 1))), ((0, -2), (3, 0)))
