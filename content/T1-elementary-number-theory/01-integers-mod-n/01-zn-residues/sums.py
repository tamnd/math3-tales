"""Every number of T1 1.1 that a reader can check. A chair is what is left of a number when all the full rounds are taken away."""
from datetime import date, timedelta
from math import gcd

NAMES = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']


def chair(n, table=7):
    return n % table


# the ticket: day 1 is a Monday
assert NAMES[chair(1)] == 'Monday' and 83 == 11*7 + 6 and NAMES[chair(83)] == 'Saturday'
walk = 1                                          # Oliver starts on the chair of day 1 and takes 83 steps
for _ in range(83): walk = chair(walk + 1)
assert walk == 0 and chair(1 + 82) == 6           # one step too many
assert [d for d in range(1, 84) if chair(d) == 6] == [6, 13, 20, 27, 34, 41, 48, 55, 62, 69, 76, 83]

# Edmund's wagon: the visit number 26, one every 83 days, the first one on day 83
assert 83*26 == 2158 == 308*7 + 2 and NAMES[chair(2158)] == 'Tuesday' and 2158 > 2000
assert chair(26) == 5 and 26 == 3*7 + 5 and 6*5 == 30 == 4*7 + 2 and chair(30) == 2
assert chair(-1*26) == chair(-5) == 2 and chair(83) == chair(-1)
# the rectangle: the full sevens, and the corner of 6 times 5 that is left
assert 77*21 + 77*5 + 6*21 + 6*5 == 83*26 and all(chair(p) == 0 for p in (77*21, 77*5, 6*21))
# the rule in general, and the warning about powers
assert all(chair(a*b) == chair(chair(a)*chair(b)) and chair(a + b) == chair(chair(a) + chair(b)) for a in range(-30, 60) for b in range(-30, 60))
assert chair(2**10) == 2 and chair(2**3) == 1 and chair(10) == 3

# seven chairs have no pair that makes nothing, twelve chairs have some
assert not [(a, b) for a in range(1, 7) for b in range(1, 7) if chair(a*b) == 0]
zero = [a for a in range(1, 12) if any(chair(a*b, 12) == 0 for b in range(1, 12))]
assert chair(3*4, 12) == 0 and zero == [2, 3, 4, 6, 8, 9, 10] == [a for a in range(1, 12) if gcd(a, 12) > 1]
assert chair(3*4, 12) == chair(3*8, 12) == 0      # so one may not divide by 3 there
assert sorted(chair(x) for x in range(-3, 4)) == list(range(7))

# at home: these dates have the same day of the week in every year
for year in range(1900, 2101):
    days = [date(year, m, m) for m in (4, 6, 8, 10, 12)]
    assert len({d.weekday() for d in days}) == 1 and all((b - a) == timedelta(63) for a, b in zip(days, days[1:], strict=False))
assert 365 == 52*7 + 1

# the puzzles
assert chair(365) == 1 and chair(366) == 2
assert 2027*4649*13 % 10 == 9 == (7*9*3) % 10
assert chair(100) == 2 and chair(100*100) == 4 and chair(10**6) == 1 and 10**6 == 142857*7 + 1
assert chair(-1) == 6 and chair(83 - 100) == 4 and NAMES[4] == 'Thursday'

# the cards: Carroll's own example, and the two lines of Gauss
assert date(1783, 9, 18).strftime('%A') == 'Thursday' and (-16 - 9) % 5 == 0 and (-7 - 15) % 11 == 0
