"""Every number and every claim of F1 3.4 that a reader can check."""
from fractions import Fraction as F
from math import gcd, isqrt, sqrt

LIST = [(3, 2), (7, 5), (17, 12), (41, 29)]                               # what Oliver cuts on Thursday
assert [(p*p, 2*q*q) for p, q in LIST] == [(9, 8), (49, 50), (289, 288), (1681, 1682)]
assert [p*p-2*q*q for p, q in LIST] == [1, -1, 1, -1]                     # too long, too short, too long, too short
for (p, q), (r, s) in zip(LIST, LIST[1:], strict=False): assert s == p+q and r == p+q+q  # the rule of Oliver
p, q = 1, 1
for _ in range(60): assert abs(p*p-2*q*q) == 1; p, q = p+2*q, p+q          # puzzle 3: it stays off by one for ever
for p in range(-40, 41):
    for q in range(-40, 41): assert (p+2*q)**2-2*(p+q)**2 == -(p*p-2*q*q)  # and this is why
assert 41*41 == 1681                                                      # Friday needs it
assert abs(41/29-sqrt(2)) < 1/2000                                        # less than half a millimetre on a rod of one metre

assert all(isqrt(2*q*q)**2 != 2*q*q for q in range(1, 200001))            # no fraction with a lower number up to 200000
for p in range(1, 60):                                                    # the four chairs
    for q in range(1, 60):
        a, b = p*p, 2*q*q
        if p % 2: assert a % 2 == 1 and b % 2 == 0
        elif q % 2: assert a % 4 == 0 and b % 4 == 2
        else: assert gcd(p, q) >= 2
# the folded paper: legs a and long side c give legs c-a and long side 2a-c
c, a = 41, 29; seen = []
while a > 1: c, a = 2*a-c, c-a; seen.append((c, a))
assert seen == [(17, 12), (7, 5), (3, 2), (1, 1)]
for a in range(1, 30):
    for c in range(1, 60): assert (2*a-c)**2-2*(c-a)**2 == -(c*c-2*a*a)
# puzzle 1: the root of 4 is 2; p*p = 4*q*q makes p even and says nothing about q
assert F(2, 1)**2 == 4 and 2*2 == 4*1*1
# puzzle 2: half of a positive fraction is smaller and positive
assert all(0 < F(p, q)/2 < F(p, q) for p in range(1, 20) for q in range(1, 20))
# the tablet
x = 1+F(24, 60)+F(51, 3600)+F(10, 216000)
assert f'{float(x):.8f}' == '1.41421296' and f'{sqrt(2):.8f}' == '1.41421356' and abs(x-F(141421296296, 10**11)) < F(1, 10**10)
y = 42+F(25, 60)+F(35, 3600); assert 30*x == y                            # side 30, and the line across
