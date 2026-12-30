"""The numbers of T1 9.1: coins of 6 and 10, tiles, remainders and three painters."""
from fractions import Fraction
from math import gcd, isqrt

SMALL, LARGE, ODD_PRICE, PRICE, TILES = 6, 10, 15, 14, 1003


def payments(price, low, high):
    """All integers (x, y) with 6x + 10y = price and x from low to high."""
    return [(x, (price - SMALL * x) // LARGE) for x in range(low, high + 1) if (price - SMALL * x) % LARGE == 0]


def payable(price):
    """Can the price be paid when no coin comes back?"""
    return any(y >= 0 for _, y in payments(price, 0, price // SMALL))


def borders(n):
    """All (x, y) with x*x - y*y = n and x > y >= 0, from the pairs of factors."""
    return sorted(((d + n // d) // 2, (n // d - d) // 2) for d in range(1, isqrt(n) + 1) if n % d == 0 and (d + n // d) % 2 == 0)


def painters():
    """All x <= y <= z with 1/x + 1/y + 1/z = 1. The bounds are those of the text."""
    found = []
    for x in range(1, 4):
        for y in range(x, 7):
            rest = 1 - Fraction(1, x) - Fraction(1, y)
            if rest > 0 and rest.numerator == 1 and rest.denominator >= y:
                found.append((x, y, rest.denominator))
    return found


if __name__ == '__main__':
    assert payments(ODD_PRICE, -50, 50) == [] and gcd(SMALL, LARGE) == 2 and not payable(PRICE)
    assert payments(PRICE, -1, 14) == [(-1, 2), (4, -1), (9, -4), (14, -7)]
    assert 4 * 6 - 10 == 14 and 2 * 6 - 10 == 2 and 14 * 6 - 7 * 10 == 14 and 5 * 6 == 3 * 10 == 30
    assert [p for p in range(1, 31) if payable(p)] == [6, 10, 12, 16, 18, 20, 22, 24, 26, 28, 30]
    assert all(payable(p) for p in range(16, 400, 2))
    assert borders(15) == [(4, 1), (8, 7)] and 4**2 - 1 == 8**2 - 7**2 == 15 and borders(9) == [(3, 0), (5, 4)]
    assert borders(14) == [] and all((borders(n) == []) == (n % 4 == 2) for n in range(1, 400))
    assert 1002 % 4 == 2 and 1002 == 2 * 501 and borders(1002) == []
    tables = [(x, y) for x in range(-50, 51) for y in range(-50, 51) if x * y == 2 * x + 2 * y]
    assert sorted(tables) == [(-2, 1), (0, 0), (1, -2), (3, 6), (4, 4), (6, 3)]
    assert sorted((x, y) for x in range(-50, 51) for y in range(-50, 51) if x * y == x + y) == [(0, 0), (2, 2)]
    assert {k * k % 4 for k in range(100)} == {0, 1} and {k**3 % 9 for k in range(-99, 100)} == {0, 1, 8}
    assert {(a + b) % 9 for a in (0, 1, 8) for b in (0, 1, 8)} == {0, 1, 2, 7, 8}
    assert TILES % 4 == 3 and TILES % 9 == 4 and TILES == 4 * 250 + 3 == 9 * 111 + 4
    assert 21 % 4 == 1 and [21 - k * k for k in range(5)] == [21, 20, 17, 12, 5] and not any(isqrt(21 - k * k)**2 == 21 - k * k for k in range(5))
    assert painters() == [(2, 3, 6), (2, 4, 4), (3, 3, 3)]
    assert painters() == [(x, y, z) for x in range(1, 60) for y in range(x, 60) for z in range(y, 60) if Fraction(1, x) + Fraction(1, y) + Fraction(1, z) == 1]
    assert [x for x in range(-20, 21) if x**2 % 3 == 2] == [] and payments(PRICE, -100, 100)[0] == (-96, 59)
    assert [(x, y) for x in range(-20, 21) for y in range(-20, 21) if 9 * x + 15 * y == 21 and 0 <= x < 6] == [(4, -1)] and gcd(9, 15) == 3
    assert borders(24) == [(5, 1), (7, 5)]
    print('ok')
