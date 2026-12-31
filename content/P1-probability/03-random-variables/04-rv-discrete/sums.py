"""The numbers of P1 3.4: the stair of the noon ferry, eight Sunday tickets, the first noon, a stair on all fractions."""
from fractions import Fraction
from itertools import product
from math import comb, exp, factorial, perm
from random import Random

NOON = [Fraction(n, 8) for n in (1, 3, 3, 1)]  # the bars of the noon ferry
SUNDAY = [comb(8, k) for k in range(9)]  # stories with k of eight people, out of 256
KICKS = [144, 91, 32, 11, 2]  # von Bortkiewicz 1898: corps and years with 0, 1, 2, 3, 4 deaths


def stair(bars, x):
    """The sum of the bars at 0, 1, 2, ... up to x."""
    return sum((p for k, p in enumerate(bars) if k <= x), Fraction(0))


def first(n, p=Fraction(1, 2)):
    """The chance that she comes on noon n for the first time."""
    return (1 - p) ** (n - 1) * p


def fractions(n):
    """The first n fractions between 0 and 1, ordered by the lower number: 1/2, 1/3, 2/3, 1/4, 3/4, ..."""
    out, d = [], 2
    while len(out) < n:
        out += [Fraction(a, d) for a in range(1, d) if Fraction(a, d).denominator == d]
        d += 1
    return out[:n]


if __name__ == '__main__':
    stories = list(product((0, 1), repeat=3))
    assert NOON == [Fraction(sum(sum(s) == k for s in stories), 8) for k in range(4)] and sum(NOON) == 1
    assert [stair(NOON, x) for x in (-1, 0, .5, 1, 1.4, 2, 3, 9)] == [Fraction(n, 8) for n in (0, 1, 1, 4, 4, 7, 8, 8)]
    # eight Sunday tickets, by trying all 256 stories
    sundays = list(product((0, 1), repeat=8))
    assert len(sundays) == 256 and SUNDAY == [sum(sum(s) == k for s in sundays) for k in range(9)] == [1, 8, 28, 56, 70, 56, 28, 8, 1]
    assert 8 * 7 // 2 == 28 and 8 * 7 * 6 == 336 and 336 // 6 == 56 and 8 * 7 * 6 * 5 == 1680 and 1680 // 24 == 70
    assert all(comb(n, k) == perm(n, k) // factorial(k) for n in range(12) for k in range(n + 1))
    assert sum(SUNDAY[5:]) == 93 and round(93 / 256, 2) == .36 and sum(SUNDAY[:5]) == 163
    # with the chance 1/3 for each person
    third = Fraction(1, 3)
    assert third ** 2 * (1 - third) ** 6 == Fraction(64, 6561) and 28 * 64 == 1792 and round(1792 / 6561, 2) == .27
    assert sum(comb(8, k) * third ** k * (1 - third) ** (8 - k) for k in range(9)) == 1
    assert sum((third ** sum(s) * (1 - third) ** (8 - sum(s)) for s in sundays if sum(s) == 2), Fraction(0)) == Fraction(1792, 6561)
    # the first noon
    assert [first(n) for n in (1, 2, 3, 4)] == [Fraction(1, 2 ** n) for n in (1, 2, 3, 4)]
    assert all(sum(first(k) for k in range(1, n + 1)) == 1 - Fraction(1, 2 ** n) for n in range(1, 30))
    assert 1 - sum(first(n) for n in (1, 2, 3)) == Fraction(1, 8) and Fraction(1, 2 ** 10) == Fraction(1, 1024)
    assert [first(n, third) for n in (1, 2, 3)] == [Fraction(1, 3), Fraction(2, 9), Fraction(4, 27)]
    assert all(1 - sum(first(k, third) for k in range(1, n + 1)) == (1 - third) ** n for n in range(1, 20))
    rng = Random(34)
    late = 0
    for _ in range(40000):
        n = 1
        while rng.random() < .5:
            n += 1
        late += n > 3
    assert abs(late / 40000 - .125) < .01
    # a bar on each fraction between 0 and 1
    assert Fraction(17, 40) in fractions(500) and max(q.denominator for q in fractions(500)[:fractions(500).index(Fraction(17, 40))]) == 40
    assert [str(q) for q in fractions(9)] == ['1/2', '1/3', '2/3', '1/4', '3/4', '1/5', '2/5', '3/5', '4/5']
    assert Fraction(1, 2) + Fraction(1, 4) + Fraction(1, 32) == Fraction(25, 32)
    assert [q for q in fractions(9)[:7] if q <= Fraction(1, 2)] == [Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(1, 5), Fraction(2, 5)]
    # Think about it
    die = list(product(range(1, 7), repeat=2))
    gaps = [sum(abs(a - b) == d for a, b in die) for d in range(6)]
    assert gaps == [6, 10, 8, 6, 4, 2] and sum(gaps) == 36 and Fraction(sum(gaps[3:]), 36) == third
    late_ship = lambda t: min((1 + Fraction(t)) / 4, Fraction(1))  # tale 3.3
    assert [late_ship(1), late_ship(2) - late_ship(1), late_ship(3) - late_ship(2)] == [Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)]
    assert Fraction(2, 3) + Fraction(2, 9) == Fraction(8, 9)
    assert Fraction(2, 3) * sum(Fraction(1, 3 ** k) for k in range(40)) > 1 - Fraction(1, 10 ** 15)
    # history: one rate for all corps
    assert sum(KICKS) == 280 and sum(k * n for k, n in enumerate(KICKS)) == 196 and 196 / 280 == .7
    fit = [280 * exp(-.7) * .7 ** k / factorial(k) for k in range(5)]
    assert [round(x) for x in fit] == [139, 97, 34, 8, 1] and [round(x, 1) for x in fit] == [139.0, 97.3, 34.1, 7.9, 1.4]
    his = [143.1, 92.1, 33.3, 8.9, 2.0, .6]  # the row of the author, page 24 of the scan
    assert round(sum(his), 1) == 280.0
    print('ok')
