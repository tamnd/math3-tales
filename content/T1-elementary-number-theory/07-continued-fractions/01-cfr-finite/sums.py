"""Checks every number of T1 7.1."""
from fractions import Fraction as F
from math import gcd


def tower(p, q):
    out = []
    while q: out.append(p//q); p, q = q, p % q
    return out


def value(a):
    x = F(a[-1])
    for k in reversed(a[:-1]): x = k+1/x
    return x


# the clock that made 366 days of the year: each day is three minutes too short, after five days a quarter of an hour
short = 1440*(1-365.2422/366)
assert 2.9 < short < 3.05 and 14.5 < 5*short < 15.2 and [36+k for k in range(1, 6)][-1] == 41
# the bells of days 43 to 49
hills = {1: (3, 2), 2: (4, 3), 3: (5, 3), 4: (7, 6), 5: (11, 6), 6: (13, 5), 7: (17, 15), 8: (19, 7), 9: (23, 14), 10: (29, 25), 11: (31, 21)}
rings = {d: [h for h, (p, s) in hills.items() if d >= s and (d-s) % p == 0] for d in range(43, 50)}
assert rings == {43: [2, 3], 44: [1, 6], 45: [8], 46: [], 47: [1, 2], 48: [3, 4], 49: [7]}

# the two strips, with a tooth of 13 millimetres
assert (67*13, 29*13) == (871, 377)
steps, a, b = [], 67, 29
while b: steps.append((a, b, a//b, a % b)); a, b = b, a % b
assert steps == [(67, 29, 2, 9), (29, 9, 3, 2), (9, 2, 4, 1), (2, 1, 2, 0)]
assert (4*2+1, 3*9+2, 2*29+9) == (9, 29, 67)
assert tower(67, 29) == [2, 3, 4, 2] and value([2, 3, 4, 2]) == value([2, 3, 4, 1, 1]) == F(67, 29)
assert (2*67, 2*29) == (134, 58)
# two wheels of 2 to 1 instead: after how many hours is the small wheel one turn behind? 9/29 of a turn each hour
assert F(67, 29)-2 == F(9, 29) and 3*F(9, 29) < 1 < 4*F(9, 29)

# at home and in the puzzles
assert tower(26, 11) == [2, 2, 1, 3] and tower(43, 19) == [2, 3, 1, 4] and tower(19, 43) == [0, 2, 3, 1, 4]
assert value([1, 2, 3, 4]) == F(43, 30)
assert tower(84, 36) == [2, 3] and gcd(84, 36) == 12 and (84//12, 36//12) == (7, 3)
print('T1 7.1 ok')
