"""The numbers of N1 16.9: the drawers, the rest of the sum for e, the tight ring around pi and the area of Niven."""
from fractions import Fraction
from math import e, factorial, pi, sin, sqrt


def ring(steps):
    """Rows (n, inner, outer) from n = 6 by doubling, with square roots only."""
    rows, n, s, c = [], 6, 1 / 2, sqrt(3) / 2
    for _ in range(steps):
        rows.append((n, n * s, n * s / c))
        c2 = sqrt((1 + c) / 2)
        n, s, c = 2 * n, s / (2 * c2), c2
    return rows


def niven(n):
    """The area under x^n (pi - x)^n sin(x) / n! from 0 to pi, by the rule of Simpson."""
    m = 2000

    def f(x):
        return (x * (pi - x))**n * sin(x) / factorial(n)
    return pi / m / 3 * sum((1 if k in (0, m) else 4 if k % 2 else 2) * f(k * pi / m) for k in range(m + 1))


NEAR_E = [(19, 7), (87, 32), (193, 71)]
NEAR_PI = [(22, 7), (333, 106), (355, 113)]
RING = ring(5)

if __name__ == '__main__':
    for near, goal in ((NEAR_E, e), (NEAR_PI, pi)):
        for p, q in near:
            print(p, q, p / q, p / q - goal)
            assert round(goal * q) == p
    print([720 // factorial(k) for k in range(7)], sum(720 // factorial(k) for k in range(7)), 720 * e)
    assert sum(720 // factorial(k) for k in range(7)) == 1957 and 0 < 720 * e - 1957 < 1 / 6
    assert Fraction(1, 7) / (1 - Fraction(1, 7)) == Fraction(1, 6)
    for row in RING:
        print(row, row[2] - row[1])
    assert abs(sin(pi / 6) - .5) < 1e-12 and 22 / 7 > RING[4][2] and RING[4][1] < 355 / 113 < RING[4][2]
    assert 3 + 10 / 71 < RING[4][1]
    print([round(niven(n), 4) for n in range(1, 8)], 24 - 2 * pi**2)
    assert abs(niven(1) - 4) < 1e-6 and abs(niven(2) - (24 - 2 * pi**2)) < 1e-6
    assert [round(niven(n), 2) for n in range(1, 7)] == [4, 4.26, 3.13, 1.76, .8, .31] and 24 * 49 - 2 * 22**2 == 208
    areas = {n: 7**n * niven(n) for n in range(1, 49)}
    assert [round(areas[n], 1) for n in (1, 2)] == [28, 208.8] and areas[16] > 10**6
    assert min(n for n in areas if areas[n] < 1) == 44 and max(areas, key=areas.get) == 16
    print([round((pi * pi / 4)**n / factorial(n), 3) for n in (1, 2, 4, 6)], 24 * 49 - 2 * 22**2)
