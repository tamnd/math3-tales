"""The numbers of tale 9.3: ten digits of e, the side of the brass plate, and the band around the wave. The drawings import them."""
from fractions import Fraction as F
from math import e, factorial, sin, sqrt

ONE = 10**12  # the column is calculated in whole units of the twelfth place


def column(n=13):
    """The pieces 1/k! with twelve places, each from the piece before by one division."""
    pieces = [ONE, ONE]
    for k in range(2, n + 1):
        pieces.append((2 * pieces[-1] + k) // (2 * k))
    return pieces


COLUMN = column()
SUM = sum(COLUMN)
ROUND = 10          # units of the twelfth place, more than all rounding together
REST = F(3 * ONE, factorial(14))
LOW, HIGH = SUM - ROUND, SUM + ROUND + int(REST) + 1

EXACT_E = sum(F(1, factorial(k)) for k in range(40))


def promise(n):
    return 3 / factorial(n + 1)


def missing(n):
    """What Alice's sum with the last piece 1/n! still lacks."""
    return EXACT_E - sum(F(1, factorial(k)) for k in range(n + 1))


def zeros(v):
    """The number of zeros after the point before the first other digit, for 0 < v < 1."""
    k = 0
    while v * 10 ** (k + 1) < 1:
        k += 1
    return k


def parts(n):
    """Oliver's way with n parts."""
    return (1 + F(1, n)) ** n


def root(n, x):
    """The copy of sqrt(1+x), nail at 0, n up to 2."""
    return sum(c * x**k for k, c in enumerate((1, .5, -.125)[:n + 1]))


def band(x):
    return x - x**3 / 6, abs(x)**5 / 120


if __name__ == '__main__':
    assert [zeros(missing(n)) for n in (3, 4, 12, 13, 14)] == [1, 2, 9, 10, 12]
    assert [zeros(EXACT_E - parts(n)) for n in (1, 12, 13, 134, 135)] == [0, 0, 1, 1, 2]
    for n, line in ((5, '.0042'), (8, '.0000083'), (10, '.000000076'), (12, '.00000000049'), (13, '.000000000035')):
        assert F(3, factorial(n + 1)) < F(line)
    print([f'{p / ONE:.12f}' for p in COLUMN], SUM, LOW, HIGH)
    assert SUM == 2718281828447 and (LOW, HIGH) == (2718281828437, 2718281828492)
    assert LOW < EXACT_E * ONE < HIGH and str(LOW)[:11] == str(HIGH)[:11] == '27182818284'
    # the rounding of the whole column is below 10 units; each line is wrong by less than 0.7 of a unit
    assert all(abs(p - F(ONE, factorial(k))) < F(7, 10) for k, p in enumerate(COLUMN)) and 11 * .7 < ROUND
    # the promise, and that it is kept
    assert [f'{promise(n):.1e}' for n in (5, 8, 10, 12, 13)] == ['4.2e-03', '8.3e-06', '7.5e-08', '4.8e-10', '3.4e-11']
    for n in range(1, 25):
        rest = EXACT_E - sum(F(1, factorial(k)) for k in range(n + 1))
        assert F(1, factorial(n + 1)) < rest < F(3, factorial(n + 1)) or n > 24
    # Oliver: mistake about 1.36/n
    assert all(abs(float(EXACT_E - parts(n)) * n - 1.359) < .02 for n in (100, 1000))
    need = e / 2 / 5e-11
    assert 2.7e10 < need < 2.75e10 and 850 < need / 3600 / 24 / 365 < 870
    assert round(float(parts(13)), 2) == 2.62
    # the plate
    assert root(2, .1) == 1.04875 and round(sqrt(1.1), 6) == 1.048809 and .1**3 / 16 - 6.25e-5 < 1e-15
    assert 1.04875 < sqrt(1.1) < 1.04875 + 6.25e-5 and round(1e5 * (sqrt(1.1) - 1.04875), 1) == 5.9
    assert root(1, .1) == 1.05 > sqrt(1.1)
    for i in range(-99, 1000):
        x = i / 100
        assert sqrt(1 + x) <= root(1, x)
        if x > 0:
            assert 0 < sqrt(1 + x) - root(2, x) <= x**3 / 16
    # the root of 2 from the nail 1.96
    x = .04 / 1.96
    assert round(1.4 * root(2, x), 6) == 1.414213 and 1.4 * x**3 / 16 < 8e-7 and abs(1.4 * sqrt(1 + x) - sqrt(2)) < 1e-12
    assert root(2, 1) == 1.375 and round(sqrt(2) - 1.375, 3) == .039 and 1 / 16 == .0625
    assert round(root(1, .02), 4) == 1.01 and .02**2 / 8 == 5e-5
    # the band
    for i in range(-1000, 1001):
        m, w = band(i / 100)
        assert abs(sin(i / 100) - m) <= w + 1e-12
    m, w = band(1)
    assert round(m, 4) == .8333 and round(w, 4) == .0083 and round(sin(1), 4) == .8415
    assert round(band(10)[1]) == 833 and round(band(10)[0]) == -157
    print('ok')
