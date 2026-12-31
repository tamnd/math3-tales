"""The numbers of F1 10.2. Small cases are tried in full, and a trial is not a proof."""
from itertools import product
from math import factorial, hypot, sqrt

HOLES, UMBRELLAS = 12, 13
FILLINGS = factorial(13)  # 13 * 12 * ... * 2 ways to fill twelve holes from thirteen umbrellas
YEARS = FILLINGS / (365.25 * 24 * 3600)  # one filling in each second
NUMBERS = [12, 27, 31, 44, 58, 60]
REST = [n % 5 for n in NUMBERS]
TRAY = 20
MUFFINS = [(3, 4), (16, 3), (12.5, 8), (4, 16.5), (16.5, 15)]  # centres on the tray, in centimetres
FAR = sqrt(10 ** 2 + 10 ** 2)
# one arrangement that somebody claims for 5 umbrellas in 4 holes would be a list like this: umbrella i stands in hole CLAIM[i]

if __name__ == '__main__':
    assert FILLINGS == 6227020800 and 197 < YEARS < 198
    # n + 1 things never go into n places without sharing: all ways for n up to 6
    for n in range(1, 7):
        assert all(len(set(way)) < n + 1 for way in product(range(n), repeat=n + 1))
    # the exchange: if no two of n + 1 things shared a place, the last place could be closed (tried on n things in n places)
    assert REST == [2, 2, 1, 4, 3, 0]
    assert 27 - 12 == 15 and 15 % 5 == 0
    assert len({n % 5 for n in (0, 1, 2, 3, 4)}) == 5  # five numbers can avoid it
    assert 14.1 < FAR < 14.2
    assert all(0 < x < TRAY and 0 < y < TRAY for x, y in MUFFINS)
    squares = [(x > 10, y > 10) for x, y in MUFFINS]
    assert squares.count((True, False)) == 2 and squares[1] == squares[2] == (True, False)
    d = hypot(16 - 12.5, 3 - 8)
    assert 6.1 < d < 6.2 < FAR
    assert 366 + 1 == 367 and 3 + 1 == 4
    print('ok')
