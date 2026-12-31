"""D1 14.4: more cards than stamps. Each number of the tale is tested here."""
from fractions import Fraction
from itertools import combinations
from math import comb, factorial, floor

LINES = list(combinations(range(6), 2))
CLEAN = {(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5)}  # the red lines of a card with no stamp: two clubs of three
ONE = set(combinations(range(4), 2)) | {(4, 5)}  # the red lines of a card with one stamp
ALL = set(LINES)


def stamps(red, n=6, k=4):
    """The groups of k guests with one colour on all their lines."""
    return [g for g in combinations(range(n), k) if len({e in red for e in combinations(g, 2)}) == 1]


def share(k):
    """The share of the cards on which one group of k has one colour."""
    return Fraction(2, 2 ** comb(k, 2))


def total(n, k):
    """The sum of the shares of all groups of k among n guests."""
    return comb(n, k) * share(k)


def clubs(k):
    """k - 1 clubs with k - 1 members: the red lines of the plan."""
    n = (k - 1) ** 2
    return n, {(a, b) for a, b in combinations(range(n), 2) if a // (k - 1) == b // (k - 1)}


if __name__ == '__main__':
    cards = 2 ** len(LINES)
    assert len(LINES) == 15 and cards == 32768 and comb(6, 4) == 15 and 2 * 2**9 == 1024 and 15 * 1024 == 15360 and cards - 15360 == 17408 and 15360 < cards / 2
    masks = [sum(1 << LINES.index(e) for e in combinations(g, 2)) for g in combinations(range(6), 4)]
    found = [sum(p & m in (0, m) for m in masks) for p in range(cards)]
    assert sum(found) == 15360 and sum(f > 0 for f in found) == 10284 and max(found) == 15 and cards - 10284 == 22484
    assert [len(stamps(r)) for r in (CLEAN, ONE, ALL)] == [0, 1, 15]
    # the shares
    assert share(4) == Fraction(1, 32) and total(6, 4) == Fraction(15, 32) and total(7, 4) == Fraction(35, 32)
    assert 2 ** comb(7, 2) == 2097152 and 35 * 2 * 2 ** (21 - 6) == 2293760 and 2 * 2**15 == 65536
    assert comb(11, 5) == 462 and share(5) == Fraction(1, 512) and total(12, 5) > 1
    assert comb(32, 10) == 64512240 and share(10) == Fraction(1, 2**44) and floor(1 / total(32, 10)) == 272695
    # the ball: a million guests and forty of a kind
    n, k = 2**20, 40
    assert n == 1048576 and comb(k, 2) == 780 and share(k) == Fraction(1, 2**779) and 20 * 40 == 800
    assert comb(n, k) < Fraction(2**800, factorial(40)) and 2**800 * share(40) == 2**21 == 2097152 and factorial(10) == 3628800 > 2**21
    assert total(n, k) < Fraction(2**21, factorial(40)) < 1 and len(str(factorial(40))) == 48 and len(str(2**21)) == 7
    assert len(str(comb(n, k))) == 193
    # for each k: 2^(1 + k/2) < k!, tested as squares
    assert all(2 ** (2 + k) < factorial(k) ** 2 for k in range(3, 60))
    assert all(comb(2 * k - 2, k - 1) < 4 ** (k - 1) for k in range(2, 60))
    # the steps for any k: 800 - 780 = 20, the square root of 32 is about 5.66, and 8 against 24
    assert 40 * 20 - 780 == 20 and round(32**.5, 2) == 5.66 < factorial(3) and 2 * 2**2 == 8 < factorial(4) == 24
    # the clubs
    for k in (3, 4, 5):
        m, red = clubs(k)
        assert m == (k - 1) ** 2 and not stamps(red, m, k)
    assert [((k - 1) ** 2, 2 ** (k // 2)) for k in (4, 10, 20, 40)] == [(9, 4), (81, 32), (361, 1024), (1521, 1048576)]
    assert (16 - 1) ** 2 == 225 < 2**8 and (14 - 1) ** 2 == 169 > 2**7
    # the exercises
    assert 2 ** comb(5, 2) == 1024 and comb(5, 4) * 2 * 2**4 == 160 and total(5, 3) == Fraction(10, 4)
    print('ok')
