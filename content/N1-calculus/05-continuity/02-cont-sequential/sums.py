"""The numbers of N1 5.2: walkers on the sheet of Monday, on the sheet of the quarrel and on the sheet of Friday."""
from fractions import Fraction as F
from math import cos, pi, sin, sqrt


def monday(t):
    return 240 + 4 * t + t * t


def friday(t):
    return 230 if t < 0 else 238


def quarrel(s):
    """Height in centimetres, s hours before noon (s > 0). The fraction 1/s is reduced by whole turns first, so the sine is exact enough."""
    turns = F(1) / F(s) / 2
    return 240 + 10 * sin(2 * pi * float(turns - turns.numerator // turns.denominator))


WALKERS = [lambda n: F(1, n), lambda n: -F(1, 2 ** n), lambda n: F((-1) ** n, n)]  # steady, halving, hopping
INSPECTOR, PAWS, CREST = (lambda n: F(1, n + 1)), (lambda n: F(2, 4 * n - 1)), (lambda n: F(2, 4 * n + 1))
SPOILER = lambda n: F(2, 2 * n + 1)  # noqa: E731

if __name__ == '__main__':
    steady, halving, hopping = WALKERS
    assert [round(float(monday(w(5))), 2) for w in WALKERS] == [240.84, 239.88, 239.24]
    assert [round(float(monday(w(20))), 2) for w in WALKERS] == [240.2, 240.0, 240.2]
    assert all(abs(monday(w(n)) - 240) <= 5 * abs(w(n)) for w in WALKERS for n in range(1, 300))
    assert steady(5) == F(1, 5) and all(abs(monday(steady(n)) - 240) < 1 for n in range(6, 2000))
    # The quarrel: three rules, three reports, for the first 500 stops.
    rows = ((INSPECTOR, 240, [F(1, 2), F(1, 3), F(1, 4)]), (PAWS, 230, [F(2, 3), F(2, 7), F(2, 11)]), (CREST, 250, [F(2, 5), F(2, 9), F(2, 13)]))
    for w, height, first in rows:
        assert [w(n) for n in (1, 2, 3)] == first
        assert all(abs(quarrel(w(n)) - height) < 1e-9 for n in range(1, 500))
    # The curve crosses 240 only at 1/n: between two of them it stays on one side.
    for n in range(1, 60):
        a, b = F(1, n + 1), F(1, n)
        side = {quarrel(a + (b - a) * F(k, 40)) > 240 for k in range(1, 40)}
        assert len(side) == 1
    # The spoiler: stop n is nearer than 1/n, and each report is 10 away from 240.
    assert [SPOILER(n) for n in (1, 2, 3, 4)] == [F(2, 3), F(2, 5), F(2, 7), F(2, 9)]
    assert all(0 < SPOILER(n) < F(1, n) and abs(abs(quarrel(SPOILER(n)) - 240) - 10) < 1e-9 for n in range(1, 500))
    # The machine: two roads with powers of ten.
    assert all(abs(quarrel(F(1, 10 ** k)) - 240) < 1e-9 for k in range(1, 9))
    assert all(round(quarrel(F(3, 10 ** k)), 2) == 231.34 for k in range(1, 9))
    assert [friday(WALKERS[2](n)) for n in range(1, 5)] == [230, 238, 230, 238]
    assert abs(sin(5 * pi / 2) - 1) < 1e-12 and abs(cos(0) - 1) < 1e-12 and 1.41 < sqrt(2) < 1.42
