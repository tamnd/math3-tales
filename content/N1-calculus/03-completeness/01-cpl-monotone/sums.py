"""Every number of N1 3.1 that a reader can check. The water of lock one is 1 + 1/4 + 1/9 + ... + 1/n^2."""
from fractions import Fraction as F
from math import isqrt, pi, sqrt


def water(n):
    return sum(F(1, k * k) for k in range(1, n + 1))


def bell(day, hour):
    """The number of the bell. Bell 1 is on Saturday at noon, and that is day 0."""
    return 24 * day + hour - 12 + 1


marks = {1: 1.0, 2: 1.25, 3: 1.361, 4: 1.424, 11: 1.558, 13: 1.571, 22: 1.6, 100: 1.635}
assert all(round(float(water(n)), 3) == m for n, m in marks.items())
assert bell(0, 22) == 11 and bell(1, 0) == 13 and bell(1, 9) == 22           # ten in the evening, midnight, breakfast on Sunday
assert water(11) - water(10) < F(1, 100) <= water(10) - water(9)             # less than a finger in one hour, for the first time
assert water(12) < water(11) + F(1, 100) < water(13)                         # so the fork breaks at midnight
for k in range(1, 9):                                                        # the rows on the door: 2^k squares, each with a side of 1/2^k at most
    row = range(2 ** k, 2 ** (k + 1))
    assert len(row) == 2 ** k and sum(F(1, n) for n in row) <= 1 and max(F(1, n) for n in row) == F(1, 2 ** k)
    assert water(2 ** (k + 1) - 1) < 2 - F(1, 2 ** k)
assert F(1, 2) + F(1, 3) == F(5, 6) and F(1, 6) * F(1, 2) == F(1, 12)        # the bare wood beside square three
assert round(2 - 1 / 12, 2) == 1.92 and round(100 / 12) == 8
assert all(water(n) <= 2 - F(1, n) for n in range(1, 200))                   # puzzle 2
assert all(F(1, n * n) < F(1, n - 1) - F(1, n) for n in range(2, 200))
assert round(pi ** 2 / 6, 4) == 1.6449 and all(water(n) < pi ** 2 / 6 < float(water(n)) + 1 / n for n in range(1, 200))
two = [(1 + 1 / n) ** n for n in (22, 23)]
assert round(two[1], 2) == 2.66 and round(2.75 - two[1], 2) == .09           # lock two at ten o'clock
assert sum(F(1, n) for n in range(1, 5)) > 2 and all(sum(F(1, n) for n in range(1, m)) > h for h, m in ((3, 12), (4, 32)))    # the slits pass each height
a = 1.0                                                                      # the lock with the root
for _ in range(20):
    assert a < 2 and sqrt(2 + a) > a
    a = sqrt(2 + a)
assert abs(a - 2) < 1e-11
assert all(1 - sum(F(1, 2 ** k) for k in range(1, n + 1)) == F(1, 2 ** n) for n in range(1, 30))    # puzzle 1
x, heron = F(2), []
for _ in range(4):
    heron.append(x)
    x = (x + 2 / x) / 2
assert heron == [2, F(3, 2), F(17, 12), F(577, 408)] and all(h * h > 2 for h in heron)
assert round(17 / 12, 5) == 1.41667 and round(577 / 408, 6) == 1.414216
assert isqrt(12 * 12) == 12 and 12 // 2 == 6 and 12 // 3 == 4 and 12 // 4 == 3                      # the door on squared paper
