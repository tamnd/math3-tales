"""The numbers of T1 9.4: strings from the nail (1, 1), the grid of fifths, the circles, the tests, and an exact turn."""
from fractions import Fraction as F
from math import gcd, isqrt

SLOPES = (F(0), F(1, 2), F(1, 3), F(2), F(3), F(5))


def second(t):
    """The second point of x^2 + y^2 = 2 on the string of slope t from (1, 1)."""
    s = -2 * (1 + t) / (1 + t * t)
    return 1 + s, 1 + t * s


def on_grid(r2, d):
    """The points with coordinates i/d, j/d on the circle x^2 + y^2 = r2."""
    return [(i, j) for i in range(-2 * d, 2 * d + 1) for j in range(-2 * d, 2 * d + 1) if i * i + j * j == r2 * d * d]


def smallest(a, b, c, top=60):
    """The smallest positive answer of a X^2 + b Y^2 = c Z^2, by search."""
    found = [(z, x, y) for z in range(1, top) for x in range(top) for y in range(top) if a * x * x + b * y * y == c * z * z]
    return min(found) if found else None


def blocked(a, b, c, p):
    """True if modulo p only answers with a common divisor p can exist: no answer of the reduced equation modulo p^2 with a unit in it."""
    q = p * p
    return not any((a * x * x + b * y * y - c * z * z) % q == 0 and (x % p or y % p or z % p) for x in range(q) for y in range(q) for z in range(q))


def turn(x, y):
    """The turn by the point (3/5, 4/5) of the circle of radius 1."""
    return F(3 * x - 4 * y, 5), F(4 * x + 3 * y, 5)


if __name__ == '__main__':
    assert [second(t) for t in SLOPES] == [
        (-1, 1), (F(-7, 5), F(-1, 5)), (F(-7, 5), F(1, 5)), (F(-1, 5), F(-7, 5)), (F(1, 5), F(-7, 5)), (F(7, 13), F(-17, 13))]
    assert all(x * x + y * y == 2 for x, y in map(second, SLOPES)) and second(F(-1)) == (1, 1)
    assert len(on_grid(2, 5)) == 12 and not on_grid(3, 5) and not any(on_grid(3, d) for d in range(1, 60))
    assert [smallest(1, 1, n) is None for n in (2, 3, 5, 7, 11, 13, 17)] == [False, True, False, True, True, False, False]
    assert 1 + 16 == 17 and [any((k * k + 1) % p == 0 for k in range(p)) for p in (5, 7, 13, 11, 17)] == [True, False, True, False, True]
    assert smallest(1, 2, 11)[0] == 1 and 3 * 3 + 2 == 11 and smallest(1, 3, 5) is None
    assert blocked(1, 1, 3, 3) and blocked(1, 3, 5, 3) and blocked(1, 3, 5, 5) and not blocked(1, 1, 5, 5)
    assert not blocked(1, 2, 11, 11) and not blocked(1, 2, 11, 2)
    assert [turn(*p) for p in ((5, 0), (5, 5), (0, 5))] == [(3, 4), (-1, 7), (-4, 3)]
    assert F(18, 5) ** 2 + F(1, 5) ** 2 == 13 and gcd(18, 5) == 1 and isqrt(16) == 4
    print('ok')
