"""The sums of A2 10.3: the values of a quadratic form depend on the field."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd

TRIES = [(F(3, 2), F(4, 5)), (F(7, 5), F(1)), (F(5, 4), F(6, 5)), (F(17, 10), F(1, 3)), (F(13, 8), F(3, 5))]


def q(x, y):
    return x * x + y * y


def values(p):
    return [[(x * x + y * y) % p for x in range(p)] for y in range(p)]


def from_three(both, first, second):
    return F(both - first - second, 2)


def polar(a, b, c, u, v):
    """B(u, v) from three readings of a x^2 + b x y + c y^2."""
    def r(w):
        return a * w[0] ** 2 + b * w[0] * w[1] + c * w[1] ** 2
    return from_three(r((u[0] + v[0], u[1] + v[1])), r(u), r(v))


if __name__ == '__main__':
    assert [q(x, y) for x, y in TRIES] == [F(289, 100), F(296, 100), F(30025, 10000), F(2701, 900), F(3000625, 1000000)]
    assert all(q(x, y) != 3 for x, y in TRIES)
    off = [abs(q(x, y) - 3) for x, y in TRIES]
    assert off == sorted(off, reverse=True)
    # no fraction gives 3: a search and the remainders
    assert not any(a * a + b * b == 3 * c * c for c in range(1, 60) for a in range(2 * c) for b in range(2 * c))
    assert {n * n % 3 for n in range(30)} == {0, 1}
    assert all(a % 3 == b % 3 == 0 for a, b in product(range(60), repeat=2) if (a * a + b * b) % 3 == 0)
    # the symmetric form comes back
    assert from_three(6, 1, 1) == 2
    for u in product(range(-2, 3), repeat=2):
        for v in product(range(-2, 3), repeat=2):
            assert polar(1, 4, 1, u, v) == u[0] * v[0] + 2 * u[0] * v[1] + 2 * u[1] * v[0] + u[1] * v[1]
            assert polar(1, 6, 5, u, v) == u[0] * v[0] + 3 * u[0] * v[1] + 3 * u[1] * v[0] + 5 * u[1] * v[1]
    # clocks
    five, seven = (Counter(v for r in values(p) for v in r) for p in (5, 7))
    assert five == {0: 9, 1: 4, 2: 4, 3: 4, 4: 4} and seven == {0: 1, **dict.fromkeys(range(1, 7), 8)}
    assert q(2, 2) % 5 == 3 and q(1, 2) % 5 == 0 and q(3, 1) % 7 == 3
    assert {n * n % 7 for n in range(7)} == {0, 1, 2, 4} and {(3 - n * n) % 7 for n in range(7)} == {3, 2, 1, 6}
    for p in (2, 3, 5, 7, 11, 13):
        assert set(range(p)) <= {v for r in values(p) for v in r}
    # equal and different kinds
    for x, y in product(range(-5, 6), repeat=2):
        assert 2 * x * x + 2 * y * y == q(x + y, x - y)
    assert q(F(1, 2), F(1, 2)) * 2 == 1 and q(F(1, 2), F(-1, 2)) * 2 == 1
    # the questions
    assert all((x * x + y * y) % 4 != 3 for x, y in product(range(4), repeat=2))
    assert not any(gcd(a, b) == 1 and a * a == 2 * b * b for a, b in product(range(1, 80), repeat=2))
    assert F(7, 5) ** 2 + F(1, 5) ** 2 == 2 and F(2) ** 2 + 1 == 5 and F(11, 5) ** 2 + F(2, 5) ** 2 == 5
    print('ok')
