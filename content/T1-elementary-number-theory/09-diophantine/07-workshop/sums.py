"""The sums of the workshop of T1 Chapter 9: the slopes and their frames, the folded corner, the floors with a border, and the puzzles."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, sqrt

SLOPES = [F(1, 2), F(1, 3), F(2, 3), F(1, 5), F(1, 4), F(3, 5), F(3, 4), F(1, 7)]


def nail(t):
    """Where the string from (-1, 0) with the slope t meets the circle of radius 1 again."""
    return (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)


def frame(t):
    x, y = nail(t)
    c = x.denominator
    assert x * x + y * y == 1 and y.denominator == c
    return int(x * c), int(y * c), c


def partner(t):
    return (1 - t) / (1 + t)


FOLDS = [(12, 17)]
while FOLDS[-1][0] > 1:
    q, p = FOLDS[-1]
    FOLDS.append((p - q, 2 * q - p))


def border(a, b):
    return 2 * a + 2 * b - 4, (a - 2) * (b - 2)


PRIMES = [n for n in range(2, 131) if all(n % d for d in range(2, isqrt(n) + 1))]

if __name__ == '__main__':
    assert [frame(t) for t in SLOPES] == [(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (15, 8, 17), (8, 15, 17), (7, 24, 25), (24, 7, 25)]
    assert [nail(t)[0] for t in SLOPES[:2]] == [F(3, 5), F(4, 5)]
    for t in SLOPES:
        assert partner(t) in SLOPES and partner(partner(t)) == t and frame(partner(t))[:2] == frame(t)[1::-1]
    for m, n in product(range(1, 60), repeat=2):  # the pair m + n, m - n gives twice the frame, with the legs changed over
        if n < m:
            u, v = m + n, m - n
            assert (u * u - v * v, 2 * u * v, u * u + v * v) == (4 * m * n, 2 * (m * m - n * n), 2 * (m * m + n * n))
    assert F(8, 5) / 2 == F(4, 5) and F(8, 5) - 1 == F(3, 5)

    FOLDS_ = [(12, 17), (5, 7), (2, 3), (1, 1)]
    assert FOLDS == FOLDS_ and [2 * q * q - p * p for q, p in FOLDS] == [-1, 1, -1, 1]
    paper = [12 * (sqrt(2) - 1) ** k for k in range(4)]
    assert [(round(q, 2), round(q * sqrt(2), 2)) for q in paper] == [(12, 16.97), (4.97, 7.03), (2.06, 2.91), (.85, 1.21)]
    print('folds', [(q, p, round(q * sqrt(2), 2), round(p - q * sqrt(2), 2)) for q, p in FOLDS])
    print('paper', [round(12 * (sqrt(2) - 1) ** k, 1) for k in range(4)])

    good = [(a, b) for a in range(3, 400) for b in range(a, 400) if border(a, b)[0] == border(a, b)[1]]
    assert good == [(5, 12), (6, 8)] and border(5, 12) == (30, 30) and border(6, 8) == (24, 24) and border(5, 7) == (20, 15)
    print('6 by 9', border(6, 9), '7 by 7', border(7, 7), '5 by 11', border(5, 11), '5 by 13', border(5, 13))

    pay = {6 * i + 10 * j + 15 * k for i, j, k in product(range(20), repeat=3)}
    assert 29 not in pay and all(n in pay for n in range(30, 90))
    ages = [x for x in range(1, 1000) if F(x, 6) + F(x, 12) + F(x, 7) + 5 + F(x, 2) + 4 == x]
    assert ages == [84]
    legs = sorted((b, isqrt(144 + b * b)) for b in range(1, 200) if isqrt(144 + b * b) ** 2 == 144 + b * b)
    assert legs == [(5, 13), (9, 15), (16, 20), (35, 37)]
    assert frame(F(2, 5)) == (21, 20, 29) and partner(F(2, 5)) == F(3, 7)
    cubes = {x ** 3 % 9 for x in range(9)}
    assert cubes == {0, 1, 8} and {(a + b + c) % 9 for a, b, c in product(cubes, repeat=3)} == {0, 1, 2, 3, 6, 7, 8} and 40 % 9 == 4
    assert [(x, k) for k in range(0, 60) for x in [isqrt(2 ** k + 1)] if x * x == 2 ** k + 1] == [(3, 3)]
    assert not [1 for x, y, z in product(range(-15, 16), repeat=3) if x ** 3 + 2 * y ** 3 == 4 * z ** 3 and (x, y, z) != (0, 0, 0)]
    left, right = 3987 ** 12 + 4365 ** 12, 4472 ** 12
    print('oliver', f'{left:.9e}', f'{right:.9e}', right / (left - right), len(str(left)))
    assert left % 9 == 0 and right % 9 != 0 and 3987 % 9 == 4365 % 9 == 0
    assert left > right and gcd(3987, 4365) == 9
    gaps = [(b - a, a) for a, b in zip(PRIMES, PRIMES[1:], strict=False)]
    assert max(gaps) == (14, 113) and len([p for p in PRIMES if p < 114]) == 30
    print('9.7 ok')
