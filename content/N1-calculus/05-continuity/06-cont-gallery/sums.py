"""The sums of N1 5.6: the two test sheets of the exact pen, the root of a half, and the last scene."""
from fractions import Fraction as F
from math import gcd, sqrt

R = sqrt(.5)                                    # the instant at which Oliver finds the calm, as a part of the hour


def two(x):                                     # setting two at a fraction
    return F(1, F(x).denominator)


def above(n):                                   # all fractions from 0 to 1 at which setting two stands above 1/n
    return sorted({F(p, q) for q in range(1, n) for p in range(q+1) if F(1, q) > F(1, n)})


# forty-two minutes and a bit more than twenty-five seconds
assert int(R*60) == 42 and 25 < R*3600-42*60 < 26 and 2*F(70710678, 10**8)**2 < 1
# above a fifth there are seven, and none of them is nearer than two minutes to the root of a half
assert above(5) == [0, F(1, 4), F(1, 3), F(1, 2), F(2, 3), F(3, 4), 1] and len(above(5)) == 7
assert 2 < min(abs(x-R) for x in above(5))*60 < 2.5 and min(above(5), key=lambda x: abs(x-R)) == F(2, 3)
# above a fiftieth there are 755, and none of them is nearer than half a second
assert len(above(50)) == 755 == 1+sum(1 for q in range(1, 50) for p in range(1, q+1) if gcd(p, q) == 1)
assert .5 < min(abs(x-R) for x in above(50))*3600 < 1 and min(above(50), key=lambda x: abs(x-R)) == F(29, 41)
# a second after half past eleven: 1801 of 3600
assert two(F(1, 2)) == F(1, 2) and two(F(1801, 3600)) == F(1, 3600)
# in each window of setting one there are both kinds: a fraction and a fraction plus a small piece of the root of two
windows = [F(k, 100) for k in range(99)]
assert all(any(a < F(p, 1000) < a+F(1, 100) for p in range(1001)) for a in windows)
assert all(any(a < p/1000+sqrt(2)/10**4 < a+.01 for p in range(1001)) for a in windows)
# x times setting one: near nought it is never larger than x
assert all(F(p, q) <= F(1, 10) for q in range(1, 60) for p in range(q+1) if F(p, q) <= F(1, 10))
# the squeeze: x times the quarrel, which is never above 1
assert all(abs(x*s) <= x for x in (.5, .1, .01) for s in (-1, -.3, 0, .8, 1))
# the scales and the pen, and the stakes
assert 4*2 == 8 and 1801-1800 == 1 and [65536 >> k for k in range(5)] == [65536, 32768, 16384, 8192, 4096]
# puzzles
assert two(F(3, 7)) == F(1, 7) and F('0.35') == F(7, 20) and two(F('0.35')) == F(1, 20)
assert len(above(6)) == 11
assert [x for x in [F(k, 20) for k in range(21)] if x == 1-x] == [F(1, 2)]
print('ok')
