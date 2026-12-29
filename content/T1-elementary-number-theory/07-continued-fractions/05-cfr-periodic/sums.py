"""Checks every number of T1 7.5."""
from fractions import Fraction as F
from math import isqrt, sqrt


def slips(n):
    """The slips (plus, by, floor) of the root of n, up to the end of the first round."""
    r = isqrt(n); m, d, a = 0, 1, r; out = [(m, d, a)]
    while len(out) == 1 or d != 1:
        m = a*d-m; assert (n-m*m) % d == 0
        d = (n-m*m)//d; a = (r+m)//d; out.append((m, d, a))
        assert a == int((sqrt(n)+m)/d) and 0 < m <= r and 0 < d <= 2*r
    return out


def fractions(a):
    p, q, out = (1, a[0]), (0, 1), [(a[0], 1)]
    for k in a[1:]:
        p, q = (p[1], k*p[1]+p[0]), (q[1], k*q[1]+q[0]); out.append((p[1], q[1]))
    return out


s = slips(61)
assert s == [(0, 1, 7), (7, 12, 1), (5, 3, 4), (7, 4, 3), (5, 9, 1), (4, 5, 2), (6, 5, 2), (4, 9, 1), (5, 4, 3), (7, 3, 4), (5, 12, 1), (7, 1, 14)]
t = [a for *_, a in s]
assert t[1:-1] == t[1:-1][::-1] == [1, 4, 3, 1, 2, 2, 1, 3, 4, 1] and t[-1] == 2*t[0] and len(t[1:]) == 11 and len(t[1:-1]) == 10
assert 14*1-7 == 7 and (61-49)//1 == 12                                # after the 14 the second slip comes again
# the first steps in the tale
assert 61-49 == 12 and 61-25 == 36 == 12*3 and 7+7 == 14 and 7+5 == 12
r = sqrt(61)
assert abs(1/(r-7)-(r+7)/12) < 1e-12 and abs((r+7)/12-1-(r-5)/12) < 1e-12 and abs(12/(r-5)-(r+5)/3) < 1e-12 and abs((r+5)/3-4-(r-7)/3) < 1e-12
assert 7*14 == 98

# the farm: 61 fields with a side of 20 metres, the pair 125 and 16
f = fractions(t)
assert f[3] == (125, 16) and 125 <= 130 and f[4] == (164, 21)
too_long = F(125, 16)*20-0
assert 4 < 100*(float(too_long)-20*r) < 5 and 156 < 20*r < 157         # 4.5 centimetres on 156 metres
# strips of one metre: what is left after each floor, in millimetres
a, b, rest = r, 1.0, []
for _ in range(8): a, b = b, a-int(a//b)*b; rest.append(round(1000*b, 1))
assert rest == [810.2, 189.8, 51.2, 36.0, 15.2, 5.5, 4.2, 1.3]

# other roots
want = {2: [1, 2], 3: [1, 1, 2], 7: [2, 1, 1, 1, 4], 10: [3, 6], 13: [3, 1, 1, 1, 1, 6], 14: [3, 1, 2, 1, 6], 19: [4, 2, 1, 3, 1, 2, 8],
         23: [4, 1, 3, 1, 8], 31: [5, 1, 1, 3, 5, 3, 1, 1, 10],
         46: [6, 1, 3, 1, 1, 2, 6, 2, 1, 1, 3, 1, 12]}
for n, w in want.items(): assert [a for *_, a in slips(n)] == w
for n in range(2, 1000):
    if isqrt(n)**2 != n: a = [x for *_, x in slips(n)]; assert a[1:-1] == a[1:-1][::-1] and a[-1] == 2*a[0]
# puzzles
assert [(m, d) for m, d, _ in slips(7)] == [(0, 1), (2, 3), (1, 2), (1, 3), (2, 1)]
assert abs(3+1/(3+sqrt(10))-sqrt(10)) < 1e-12
# the cards: Galois was 17 in April 1829; the cube root of 2
assert 1829-1811-1 == 17
c, cube = 10**60, []
lo, hi = c, 2*c
while hi-lo > 1: mid = (lo+hi)//2; lo, hi = (mid, hi) if mid**3 <= 2*c**3 else (lo, mid)
x = F(lo, c)
for _ in range(36): k = x.numerator//x.denominator; cube.append(k); x = 1/(x-k)
assert cube[:16] == [1, 3, 1, 5, 1, 1, 4, 1, 1, 8, 1, 14, 1, 10, 2, 1] and cube[35] == 534
print('T1 7.5 ok')
