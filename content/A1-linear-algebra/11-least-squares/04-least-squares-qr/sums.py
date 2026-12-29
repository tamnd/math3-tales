"""The numbers of A1 11.4: the clock of the dome, a machine with eight wheels, and the finger on the middle night."""
from fractions import Fraction as F
from math import isclose, sqrt

LIGHT = [F(3, 2), F(9, 2), F(5), F(11, 2), F(17, 2)]
NIGHTS = [10957 + i for i in range(5)]


def eight(x):
    """What the eight wheels keep of a number: its first eight figures."""
    s = str(int(x))
    return int(s[:8] + '0' * (len(s) - 8))


def machine(origin):
    """The sum of the squares, the number to take away from it, what is left, and the right side, counted from a night."""
    n = [k - origin for k in NIGHTS]
    squares = 0
    for v in n:
        squares = eight(squares + eight(v * v))
    away = eight(F(eight(sum(n) ** 2), 5))
    return squares, away, squares - away, sum(v * y for v, y in zip(n, LIGHT, strict=False)) - sum(n) * F(sum(LIGHT), 5)


def fit(nights, light):
    """Start and step, first from the mean and then walked back."""
    m = F(sum(nights), len(nights))
    step = F(sum((v - m) * y for v, y in zip(nights, light, strict=False)), sum((v - m) ** 2 for v in nights))
    return F(sum(light), len(light)) - step * m, step


S1, S2 = sum(NIGHTS), sum(v * v for v in NIGHTS)
assert (S1, S2, sum(v * y for v, y in zip(NIGHTS, LIGHT, strict=False)), sum(LIGHT)) == (54795, 600498415, 273990, 25)
assert F(S1 * S1, 5) == 600498405 and S2 - F(S1 * S1, 5) == 10
assert machine(0) == (600498400, 600498400, 0, 15)
assert 10957 ** 2 == 120055849 and eight(10957 ** 2) == 120055840
assert machine(10959) == (10, 0, 10, 15) and machine(1)[2] == -10
assert {machine(k)[2] for k in range(10960)} == {-20, -10, 0, 10, 11}

START, STEP = fit(NIGHTS, LIGHT)
assert (START, STEP) == (F('-16433.5'), F(3, 2)) and 10959 * STEP == F('16438.5')
assert START + STEP * (10957 + 12) == 20 == 5 + STEP * 10 and int(-START / 180) == 91
assert fit(range(5), LIGHT) == (2, F(3, 2))                   # the same line, counted from the first Monday
assert [n - F(S1, 5) for n in NIGHTS] == [-2, -1, 0, 1, 2]
# R x = Q^T b
q1, q2 = [1 / sqrt(5)] * 5, [k / sqrt(10) for k in (-2, -1, 0, 1, 2)]
dot = lambda u, v: sum(float(a) * float(b) for a, b in zip(u, v, strict=True))
assert isclose(dot(q1, NIGHTS), 10959 * sqrt(5)) and isclose(dot(q1, LIGHT), 5 * sqrt(5))
assert isclose(dot(q2, NIGHTS), sqrt(10), rel_tol=1e-6) and isclose(dot(q2, LIGHT), 15 / sqrt(10))

# puzzles
assert fit((1, 0, -1), (4, 2, 1)) == (F(7, 3), F(3, 2))
assert fit(range(4), (1, 2, 2, 4)) == (F(9, 10), F(9, 10)) and F(9, 10) * F(5, 2) == F(9, 4)
assert fit((100, 101, 105), (3, 4, 8))[1] == 1 and F(100 + 101 + 105, 3) == 102
# the card
assert 2435839 - 2400000 < 2 ** 18 < 2435839 and 2 ** 18 // 365 > 700
