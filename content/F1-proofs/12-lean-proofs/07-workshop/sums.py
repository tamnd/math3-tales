"""Numbers of the workshop of F1 12: six broken pages, three sheets of paper, and the chain of fractions near the root of 2."""
from fractions import Fraction
from math import isqrt, sqrt

SHEETS = [('A3', 420, 297), ('A4', 297, 210), ('A5', 210, 148)]
MISS = [(name, a * a, 2 * b * b, a * a - 2 * b * b) for name, a, b in SHEETS]
CHAIN = [(3, 2)]
for _ in range(4):
    a, b = CHAIN[-1]
    CHAIN.append((a + 2 * b, a + b))


def divides(d, n):
    return n % d == 0


if __name__ == '__main__':
    x = 2
    assert x * x == 2 * x and x * x - 4 == 2 * x - 4 == (x + 2) * (x - 2) == 2 * (x - 2) == 4 * 0 == 0 and x + 2 == 4 != 2
    assert [m for m in range(-9, 10) if 1 + m == 0] == [-1] and [m for m in range(-9, 10) if 2 + m == 0] == [-2]
    assert not all(9 % d for d in range(2, 9)) and [n for n in range(3, 11, 2) if any(n % d == 0 for d in range(2, n))] == [9]
    assert (-3) ** 2 == 3 ** 2 == 9 and [n for n in range(100) if not n * n > n] == [0, 1] and all(n * n >= 2 * n > n for n in range(2, 99))
    assert MISS == [('A3', 176400, 176418, -18), ('A4', 88209, 88200, 9), ('A5', 44100, 43808, 292)]
    assert Fraction(297, 210) == Fraction(99, 70) and 99 ** 2 == 9801 == 2 * 70 ** 2 + 1
    assert Fraction(297, 2) == Fraction(1485, 10) and 210 ** 2 - 2 * 148.5 ** 2 == -4.5
    assert abs(210 * sqrt(2) - 296.98) < 0.01 and 210 ** 2 + 210 ** 2 == 88200
    assert not [a for b in range(1, 5000) for a in (isqrt(2 * b * b), isqrt(3 * b * b)) if a * a in (2 * b * b, 3 * b * b)]
    assert CHAIN == [(3, 2), (7, 5), (17, 12), (41, 29), (99, 70)]
    assert [a * a - 2 * b * b for a, b in CHAIN] == [1, -1, 1, -1, 1]
    assert all((a + 2 * b) ** 2 - 2 * (a + b) ** 2 == -(a * a - 2 * b * b) for a in range(60) for b in range(60))
    assert (99 + 140, 99 + 70) == (239, 169) and 239 ** 2 == 57121 == 2 * 169 ** 2 - 1
    assert all((n * n + n) % 2 == 0 for n in range(500)) and all((m + n) % 2 == 0 for m in range(1, 99, 2) for n in range(1, 99, 2))
    assert [d for d in range(1, 13) if divides(d, 4) or divides(d, 6)] == [1, 2, 3, 4, 6]
    assert [d for d in range(1, 13) if divides(d, 4) and divides(d, 6)] == [1, 2]
    print('F1 12, workshop: all numbers are right')
