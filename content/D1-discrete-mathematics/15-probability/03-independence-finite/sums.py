"""The sums of D1 15.3: two tables of winds in 120 weeks, coins, three facts, and a telegraph line."""
from fractions import Fraction as F
from itertools import product

WEEKS = 120
MONDAY = dict(first=40, friday=30, both=10)      # weeks with west wind on Monday, on Friday, on both days
THURSDAY = dict(first=36, friday=30, both=24)
WORKS, STATIONS = F(95, 100), 4


def shares(w):
    """The share of west wind on Friday: after west wind on the first day, after another wind, and in all weeks."""
    return F(w['both'], w['first']), F(w['friday'] - w['both'], WEEKS - w['first']), F(w['friday'], WEEKS)


LINE = WORKS ** STATIONS
SPARE = (1 - (1 - WORKS) ** 2) ** STATIONS

if __name__ == '__main__':
    assert shares(MONDAY) == (F(1, 4), F(1, 4), F(1, 4)) and MONDAY['friday'] - MONDAY['both'] == 20 and WEEKS - 40 == 80
    assert F(MONDAY['both'], MONDAY['friday']) == F(1, 3) == F(MONDAY['first'], WEEKS)
    assert F(MONDAY['both'], WEEKS) == F(1, 12) == F(1, 3) * F(1, 4)
    assert shares(THURSDAY) == (F(2, 3), F(6, 84), F(1, 4)) and F(6, 84) == F(1, 14)
    # sun and rain never come together: weights 0.4 and 0.1
    assert F(4, 10) * F(1, 10) != 0
    rows = list(product('HT', repeat=6))
    left = [r for r in rows if r[:5] == tuple('HHHHH')]
    assert len(rows) == 64 and len(left) == 2 and sum(r[5] == 'T' for r in left) == 1
    # ten buttons, five red: after five red ones no red one is left
    pairs = list(product('HT', repeat=2))
    facts = dict(red=lambda p: p[0] == 'H', blue=lambda p: p[1] == 'H', same=lambda p: p[0] == p[1])
    def chance(*names):
        return F(sum(all(facts[n](p) for n in names) for p in pairs), 4)
    assert all(chance(n) == F(1, 2) for n in facts)
    assert chance('red', 'blue') == chance('red', 'same') == chance('blue', 'same') == F(1, 4)
    assert chance('red', 'blue', 'same') == F(1, 4) != F(1, 8)
    assert round(float(LINE), 3) == .815 and 1 - (1 - WORKS) ** 2 == F('0.9975') and round(float(SPARE), 3) == .990
    # Think about it
    dice = list(product(range(1, 7), repeat=2))
    def p(f):
        return F(sum(map(f, dice)), 36)
    seven, eight, red = (lambda d: sum(d) == 7), (lambda d: sum(d) == 8), (lambda d: d[0] == 3)
    assert p(lambda d: seven(d) and red(d)) == F(1, 36) == p(seven) * p(red)
    assert p(lambda d: eight(d) and red(d)) == F(1, 36) != p(eight) * p(red) == F(5, 216)
    assert F(1, 36) / p(eight) == F(1, 5)
    assert (1 - F(1, 6)) ** 4 == F(625, 1296) and round(1 - 625 / 1296, 3) == .518
    print('ok')
