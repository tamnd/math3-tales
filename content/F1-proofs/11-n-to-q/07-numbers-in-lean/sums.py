"""The numbers of F1 11.7: receipts, plus with and without its word, the lowest terms, one divided by seven. No Lean is run here."""
from fractions import Fraction as F
from math import gcd

ZERO = ()


def succ(n):
    return (n,)


def receipt(n):
    return ZERO if n == 0 else succ(receipt(n - 1))


def value(r):
    return 0 if r == ZERO else 1 + value(r[0])


def words(n):
    return 'zero' if n == 0 else 'succ zero' if n == 1 else f'succ ({words(n - 1)})'


def add(m, n, step=succ, first=lambda m: m):
    """Plus by two lines. Oliver's version has step = nothing."""
    return first(m) if n == ZERO else step(add(m, n[0], step, first))


def lowest(a, b):
    """The one ticket of the class with a lower number above 0 and no common factor."""
    g = gcd(a, b) * (1 if b > 0 else -1)
    return a // g, b // g


def decimals(a, b, n):
    return str(a * 10**n // b).zfill(n)


if __name__ == '__main__':
    r = receipt
    assert words(2) == 'succ (succ zero)' and words(4) == 'succ (succ (succ (succ zero)))' and words(4).count('succ') == 4
    assert len({r(n) for n in range(30)}) == 30 and r(1) != r(4)
    assert all(value(add(r(m), r(n))) == m + n for m in range(9) for n in range(9))
    lost = lambda m, n: value(add(r(m), r(n), step=lambda x: x))  # noqa: E731
    assert lost(3, 2) == 3 and lost(0, 1) == 0
    first = lambda m, n: value(add(r(m), r(n), first=lambda m: ZERO))  # noqa: E731
    assert [first(3, n) for n in range(3)] == [0, 1, 2] and all(first(0, n) == n for n in range(20))
    assert F(1, 3) + F(1, 6) == F(1, 2) and 1 * 6 + 1 * 3 == 9 and 3 * 6 == 18 and gcd(9, 18) == 9 and lowest(9, 18) == (1, 2)
    assert lowest(6, 8) == (3, 4) == lowest(9, 12) and lowest(10, 4) == (5, 2) and lowest(10, -4) == (-5, 2)
    assert decimals(1, 7, 12) == '142857142857'
    for a in range(-12, 13):
        for b in [*range(-12, 0), *range(1, 13)]:   # a test, not a proof: one member of each class is in lowest terms
            c, d = lowest(a, b)
            assert d > 0 and gcd(c, d) == 1 and a * d == b * c
    print('11.7 ok')
