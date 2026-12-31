"""The sums of D1 15.1: a book of 1000 mornings, and two dice."""
from fractions import Fraction as F
from itertools import product

BOOK = [400, 300, 200, 100]                       # sun, cloud, fog, rain
WEIGHTS = [F(n, sum(BOOK)) for n in BOOK]
PAIRS = list(product(range(1, 7), repeat=2))      # (red, blue)
WAYS = {s: sum(a + b == s for a, b in PAIRS) for s in range(2, 13)}
DOUBLES = [p for p in PAIRS if p[0] == p[1]]
TEN = [p for p in PAIRS if sum(p) >= 10]
WOKEN = [p for p in PAIRS if p in DOUBLES or p in TEN]
SIX = [p for p in PAIRS if 6 in p]

if __name__ == '__main__':
    assert sum(BOOK) == 1000 and sum(WEIGHTS) == 1 and WEIGHTS == [F(4, 10), F(3, 10), F(2, 10), F(1, 10)]
    assert WEIGHTS[2] + WEIGHTS[3] == F(3, 10) and WEIGHTS[0] + WEIGHTS[1] == F(7, 10)
    assert len(PAIRS) == 36 and [WAYS[s] for s in range(2, 13)] == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
    assert F(WAYS[7], 36) == F(1, 6) and WAYS[12] == 1 and F(6, 36) != F(1, 11)
    assert len(DOUBLES) == 6 and len(TEN) == 6 == 3 + 2 + 1
    assert [p for p in DOUBLES if p in TEN] == [(5, 5), (6, 6)]
    assert len(WOKEN) == 10 == 6 + 6 - 2
    assert len(SIX) == 11 and 36 - 25 == 11
    # Think about it
    coins = list(product('HT', repeat=2))
    assert [sum(c.count('H') == k for c in coins) for k in (0, 1, 2)] == [1, 2, 1]
    assert 1 - F(6, 36) == F(5, 6)
    assert F(100 - 40, 1000) + F(200 - 30, 1000) + F(70, 1000) == F(3, 10)
    # Galileo: three dice
    three = list(product(range(1, 7), repeat=3))
    assert len(three) == 216 and sum(sum(t) == 10 for t in three) == 27 and sum(sum(t) == 9 for t in three) == 25
    for s in (9, 10):
        assert len({tuple(sorted(t)) for t in three if sum(t) == s}) == 6
    print('ok')
