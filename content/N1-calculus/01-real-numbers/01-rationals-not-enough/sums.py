"""The numbers of N1 1.1: marks near the landing, and why none of them is there."""
from fractions import Fraction as F
from math import gcd, isqrt

LENGTH = 100  # metres
ROOT = 2 ** .5
TRIES = [F(1), F(3, 2), F(7, 5), F(17, 12), F(41, 29)]


def off(q):
    """Metres past the landing, and below zero when the ferry is short of it."""
    return (float(q) - ROOT) * LENGTH


def better(q):
    a, b = q.numerator, q.denominator
    return F(2 * a + 2 * b, a + 2 * b)


def chain(q, n):
    out = [q]
    for _ in range(n):
        out.append(better(out[-1]))
    return out


SHORT, OVER = chain(F(1), 4), chain(F(2), 4)

if __name__ == '__main__':
    assert [round(off(q), 3) for q in TRIES] == [-41.421, 8.579, -1.421, .245, -.042]
    assert [q * q for q in TRIES] == [1, F(9, 4), F(49, 25), F(289, 144), F(1681, 841)]
    assert [q.numerator ** 2 - 2 * q.denominator ** 2 for q in TRIES] == [-1, 1, -1, 1, -1]
    assert SHORT == [1, F(4, 3), F(7, 5), F(24, 17), F(41, 29)]
    assert OVER == [2, F(3, 2), F(10, 7), F(17, 12), F(58, 41)]
    assert F(58, 41) - F(41, 29) == F(1, 1189) and round(100 / 1189 * 100, 1) == 8.4
    assert 24 ** 2 - 2 * 17 ** 2 == -2 == 2 * (7 ** 2 - 2 * 5 ** 2)
    for b in range(1, 200):
        for a in range(1, 400):
            if gcd(a, b) > 1:
                continue
            assert a * a != 2 * b * b
            assert (2 * a + 2 * b) ** 2 - 2 * (a + 2 * b) ** 2 == 2 * (a * a - 2 * b * b)
            q, p = F(a, b), better(F(a, b))
            assert (q < p and p * p < 2) if q * q < 2 else (p < q and p * p > 2)
            assert p - q == F(2 * b * b - a * a, b * (a + 2 * b))
    assert F(141421356, 10 ** 8) ** 2 == F(19999999932878736, 10 ** 16)
    assert (F(3, 2) + F(7, 5)) / 2 == F(29, 20)
    assert F(3, 2) ** 2 == F(9, 4)
    tablet = 1 + F(24, 60) + F(51, 3600) + F(10, 216000)
    assert tablet == F(30547, 21600) and tablet ** 2 != 2 and isqrt(2) == 1
    assert round(float(tablet), 6) == 1.414213
    assert all(a * a % 2 == a % 2 for a in range(50))
    # question 1: the diagonal of a floor with the sides 3 and 4 is 5; question 2: 3 b^2 = a^2 has no solution either
    assert 3 ** 2 + 4 ** 2 == 25 and all(isqrt(3 * b * b) ** 2 != 3 * b * b for b in range(1, 5000))
    print('ok')
