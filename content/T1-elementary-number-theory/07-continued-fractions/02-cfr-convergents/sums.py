"""Checks every number of T1 7.2."""
from fractions import Fraction as F
from math import gcd


def value(a):
    x = F(a[-1])
    for k in reversed(a[:-1]): x = k+1/x
    return x


def fractions(a):
    """The new way: floor times the last one, plus the one before."""
    p, q, out = (1, a[0]), (0, 1), [(a[0], 1)]
    for k in a[1:]:
        p, q = (p[1], k*p[1]+p[0]), (q[1], k*q[1]+q[0]); out.append((p[1], q[1]))
    return out


chimes = [2, 3, 4, 2]
assert fractions(chimes) == [(2, 1), (7, 3), (30, 13), (67, 29)]
assert (3*2+1, 3*1+0, 4*7+2, 4*3+1, 2*30+7, 2*13+3) == (7, 3, 30, 13, 67, 29)
for a in (chimes, [12, 2, 1, 2, 2], [1, 1, 1, 1, 1, 1], [1, 2, 3, 4], [3, 7, 15, 1]):
    f = fractions(a)
    for n in range(len(a)):
        assert F(*f[n]) == value(a[:n+1]) and gcd(*f[n]) == 1
        if n: assert f[n][0]*f[n-1][1]-f[n-1][0]*f[n][1] == (-1)**(n-1)

# three and a quarter instead of three
x = F(13, 4)
assert (x*2+1, x*1+0) == (F(15, 2), F(13, 4)) and (4*(x*2+1), 4*x) == (30, 13)

# one tooth: 29 turns of the large wheel
assert (29*30, 67*13) == (870, 871) and (7*13, 30*3, 7*1, 2*3) == (91, 90, 7, 6)
# Tuesday at six to Friday at six; the large wheel turns once in an hour
want, hours = F(67, 29), 72
off = {k: (F(*k)-want)*hours for k in ((2, 1), (7, 3), (66, 29), (30, 13), (97, 42))}
late = {k: float(-v/want*60) for k, v in off.items()}
assert 22 < -off[2, 1] < 23
assert round(late[7, 3]) == -43 and 60 < late[66, 29] < 66 and 4.9 < late[30, 13] < 5.1 and abs(late[97, 42]) < 2
assert F(72, 29) > 2 and round(72/29, 1) == 2.5                       # teeth of the small wheel until Friday
assert round(96/43, 1) == 2.2                                          # the teeth must be wider, because the axles stay

# puzzles
assert fractions([12, 2, 1, 2, 2]) == [(12, 1), (25, 2), (37, 3), (99, 8), (235, 19)]
assert abs(19*365.2422/29.530589-235) < .01
assert fractions([1]*6) == [(1, 1), (2, 1), (3, 2), (5, 3), (8, 5), (13, 8)]
assert 45*7-16*20 == -5 and 45*5-16*14 == 1                            # 45/16 and 20/7 are no neighbours, 45/16 and 14/5 are
assert fractions([2, 1, 4, 3]) == [(2, 1), (3, 1), (14, 5), (45, 16)]
# the card
assert abs(44/37-2**.25) < 2e-5 and fractions([1, 5, 3, 1, 1])[-1] == (44, 37)
print('T1 7.2 ok')
