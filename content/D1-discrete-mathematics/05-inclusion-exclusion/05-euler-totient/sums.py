"""The numbers of D1 5.5: 360 people on the square at midnight, and 96 lamps."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod


def phi(n): return sum(gcd(m, n) == 1 for m in range(1, n+1))


def primes(n): return [p for p in range(2, n+1) if n % p == 0 and all(p % q for q in range(2, p))]


def long_line(n): return sum((-1)**k*(n//prod(c)) for k in range(len(primes(n))+1) for c in combinations(primes(n), k))


def short_line(n): return n*prod((1-F(1, p) for p in primes(n)), start=F(1))


def call(n, calls):
    """Who goes at each call, if whoever has gone is no longer there."""
    here, goes = set(range(1, n+1)), []
    for d in calls:
        now = {m for m in here if m % d == 0}; goes.append(len(now)); here -= now
    return goes, here


hall = range(1, 361)
# The paper of Counter Three, first alone and then with what is given back.
assert primes(360) == [2, 3, 5] and [360//p for p in (2, 3, 5)] == [180, 120, 72] and 180+120+72 == 372
assert 360-372 == -12 and [360//d for d in (6, 10, 15, 30)] == [60, 36, 24, 12]
assert 360-180-120-72+60+36+24-12 == 96 == phi(360) == long_line(360) == short_line(360) == 360*F(1, 2)*F(2, 3)*F(4, 5)
# Going past nothing and back: the picture.
steps = [360]
for d in (-180, -120, -72, 60, 36, 24, -12): steps.append(steps[-1]+d)
assert steps == [360, 180, 60, -12, 48, 84, 108, 96]
# On the square: 180 go, then 60, then 24, and that is a half, a third and a fifth of what is left.
goes, here = call(360, (2, 3, 5))
assert goes == [180, 60, 24] and len(here) == 96 and F(60, 180) == F(1, 3) and F(24, 120) == F(1, 5)
assert here == {m for m in hall if gcd(m, 360) == 1}
# The fours are nothing new, and Oliver orders 72 lamps, 24 too few.
assert not any(m % 4 == 0 for m in here) and 96*F(3, 4) == 72 and 96-72 == 24
# The first row, and the other eleven.
row = [m for m in range(1, 31) if m in here]
assert row == [1, 7, 11, 13, 17, 19, 23, 29] and all([m-30*k for m in range(30*k+1, 30*k+31) if m in here] == row for k in range(12)) and 12*8 == 96
# The numbers of the people: who stays and who goes, and how often.
times = lambda m: sum(m % p == 0 for p in (2, 3, 5))
assert all(times(m) == 0 for m in (7, 11, 13, 17, 23, 349, 353)) and times(6) == 2 and times(30) == times(360) == 3
assert sum(times(m) == 3 for m in hall) == 12 and sum(m % 6 == 0 for m in hall) == 60
# The secret: both lines agree for each n, and phi(8) is 4.
assert all(phi(n) == long_line(n) == short_line(n) for n in range(1, 700)) and phi(8) == 4
# The puzzles.
assert phi(100) == 40 == 100*F(1, 2)*F(4, 5) and phi(60) == 16 and [n for n in range(1, 700) if phi(n) % 2] == [1, 2]
assert 7+353 == 11+349 == 360 and all((gcd(m, 360) == 1) == (gcd(360-m, 360) == 1) for m in range(1, 360)) and gcd(180, 360) > 1
# Not quite true: with 100 people the thirds do not come out.
assert 100//3 == 33 and 100-50-33+16 == 33 == len(call(100, (2, 3))[1]) and 100*F(1, 2)*F(2, 3) != 33
# The postcard: about six pairs in ten are strangers.
assert abs(sum(gcd(a, b) == 1 for a in range(1, 401) for b in range(1, 401))/160000-.608) < .002
# The play: each two calls that do the same as three (2 and 3 leave nobody for 6).
for n in (60, 120):
    assert call(n, (2, 3, 6))[0][2] == 0 == call(n, (2, 4))[0][1] and len(call(n, (2, 3, 5))[1]) == phi(30)*n//30
    assert all(n % d == 0 for d in range(2, 7))
print('ok')
