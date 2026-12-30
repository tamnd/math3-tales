"""The numbers of G1 11.1: two walks in the Kingdom of Fractions, and two rulers for each of two roads.

The theorem that the climbing ruler makes the road complete is @thm in handbook G1 11.1. A program cannot check it for all walks,
so it checks the inequality that the proof uses, on a fine net of places.
"""
from fractions import Fraction as F
from itertools import pairwise
from math import atan, degrees, floor, isqrt, pi, sqrt, tan

WALK = [F(isqrt(2 * 100**k), 10**k) for k in range(6)]  # 1, 1.4, 1.41, ...: the square root of 2, cut after k digits
FROM_ABOVE = [w + F(1, 10**k) for k, w in enumerate(WALK)]  # 2, 1.5, 1.42, 1.415, ...
HALVES = [F(1, 2**k) for k in range(1, 6)]  # 1/2, 1/4, ..., 1/32


def pole(x):
    """The height of the lamp pole at the place x of the road between the hedges."""
    return 1 / (x * (1 - x))


def climb(x, y):
    """The climbing ruler: the way along the ground and the difference of the two poles."""
    return abs(x - y) + abs(pole(x) - pole(y))


def turn(x):
    """The angle of the telescope that looks at the place x of the endless road, in degrees."""
    return degrees(atan(x))


def harmonic(n):
    return sum(F(1, k) for k in range(1, n + 1))


POLES = [pole(x) for x in HALVES]
CLIMBS = [climb(a, b) for a, b in pairwise(HALVES)]
TURNS = [turn(n) for n in (1, 2, 3, 4, 5, 10, 100)]
OLIVER = [harmonic(n) for n in (1, 2, 4, 8, 16)]


if __name__ == '__main__':
    assert [str(float(w)) for w in WALK] == ['1.0', '1.4', '1.41', '1.414', '1.4142', '1.41421']
    for k, w in enumerate(WALK):
        assert w**2 < 2 < (w + F(1, 10**k))**2
        assert all(abs(v - w) < F(1, 10**k) for v in WALK[k:])  # all later stops lie nearer than one unit of the last digit
        assert 0 < FROM_ABOVE[k] - w <= F(1, 10**k)
    assert [float(a) for a in FROM_ABOVE[1:4]] == [1.5, 1.42, 1.415]
    # p^2 = 2 q^2 cannot be: the number of factors 2 is even on the left and odd on the right
    twos = lambda n: 0 if n % 2 else 1 + twos(n // 2)
    assert all(twos(p * p) % 2 == 0 and twos(2 * p * p) % 2 == 1 for p in range(1, 2000))

    assert [round(float(h), 2) for h in OLIVER] == [1.0, 1.5, 2.08, 2.72, 3.38]
    assert all(harmonic(2 * n) - harmonic(n) >= F(1, 2) for n in range(1, 200))
    assert harmonic(30) < 4 < harmonic(31)  # he goes past post 4 at his step 31

    assert POLES == [4, F(16, 3), F(64, 7), F(256, 15), F(1024, 31)]
    assert [round(float(p), 2) for p in POLES] == [4.0, 5.33, 9.14, 17.07, 33.03]
    assert [round(float(c), 2) for c in CLIMBS] == [1.58, 3.93, 7.99, 16.0]
    net = [F(k, 1000) for k in range(1, 1000)]
    assert all(climb(x, y) >= abs(x - y) for x in net[::37] for y in net[::41])
    for M in (5, 10, 100):  # a pole is at most M high only at distance 1/M or more from both hedges
        assert all(x >= F(1, M) and 1 - x >= F(1, M) for x in net if pole(x) <= M)

    assert [round(t, 1) for t in TURNS] == [45.0, 63.4, 71.6, 76.0, 78.7, 84.3, 89.4]
    assert [round(turn(n + 1) - turn(n), 1) for n in (1, 2, 3, 4)] == [18.4, 8.1, 4.4, 2.7]
    dial = lambda x: tan(pi * x - pi / 2)  # the map of the handbook from the road between the hedges to the endless road
    assert abs(dial(.5)) < 1e-12 and abs(dial(.75) - 1) < 1e-12 and abs(dial(.25) + 1) < 1e-12
    assert all(abs(turn(dial(x / 100)) - (180 * x / 100 - 90)) < 1e-9 for x in range(1, 100))
    assert floor(sqrt(2) * 1e5) == 141421
    print('ok')
