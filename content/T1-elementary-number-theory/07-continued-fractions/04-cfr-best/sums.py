"""Checks every number of T1 7.4."""
from fractions import Fraction as F
from math import radians, sin


def fractions(a):
    p, q, out = (1, a[0]), (0, 1), [(a[0], 1)]
    for k in a[1:]:
        p, q = (p[1], k*p[1]+p[0]), (q[1], k*q[1]+q[0]); out.append((p[1], q[1]))
    return out


def years(p, q, x=F(2422, 10000)): return float(1/abs(x-F(p, q)))


# the spot: a hundred years have 36,500 days, 24 more and 22 hundredths of a step
x = F(2422, 10000)
assert 100*365+24 == 36524 and 100*(365+x) == F(3652422, 100)
step = 3.2/sin(radians(40))**2*radians(.4)                     # hole 3.2 m high, noon sun 40 degrees high, in spring 0.4 degrees more each day
assert .05 < step < .06
a, b, floors, rests = 10000, 2422, [], []
while b: floors.append(a//b); a, b = b, a % b; rests.append(b)
assert floors == [4, 7, 1, 3, 4, 1, 1, 1, 2] and rests[:4] == [312, 238, 74, 16]
f = fractions([0]+floors)
assert f[:6] == [(0, 1), (1, 4), (7, 29), (8, 33), (31, 128), (132, 545)]
assert [int(years(*k)) for k in f[1:5]] == [128, 1218, 4459, 80000]
assert [F(p, q) > x for p, q in f[1:5]] == [True, False, True, False]

# Edmund's rule leaves out nothing; leave out one long tooth in 128 and it is the best wheel
assert F(1, 4)-F(1, 128) == F(31, 128) and 128 == 4*32
# 33 against 128
assert 33*128 == 4224 and 8*128 == 1024 and 31*33 == 1023 and 33*100 == 3300 < 4224
between = [(p, q) for q in range(1, 300) for p in range(q) if F(31, 128) < F(p, q) < F(8, 33) and F(p, q).denominator == q]
assert between[:4] == [(39, 161), (47, 194), (55, 227), (63, 260)] and (31+8, 128+33) == (39, 161) and (39+8, 161+33) == (47, 194)
for p, q in between:
    u, v = 8*q-33*p, 128*p-31*q
    assert u >= 1 and v >= 1 and q == 128*u+33*v
# no wheel up to 160 teeth is nearer than 128, none up to 94 nearer than 33
d = {q: abs(F(round(x*q), q)-x) for q in range(1, 400)}
assert not [q for q in d if d[q] < d[128]] and min(q for q in d if d[q] < d[33]) == 95 and 29+33 == 62
assert int(years(23, 95)) == 10555 and round(x*95) == 23 and (7+2*8, 29+2*33) == (23, 95) and (7+8, 29+33) == (15, 62)
# miss times q squared
for n in range(1, 5):
    p, q = f[n]; assert abs(x-F(p, q)) < F(1, q*q)
# the apprentice: eleven years, two birthdays; 31 long teeth, and the gap is the last one of the turn
ages = [12+4*k for k in range(32)]
assert [k for k in range(1, 12) if k % 4 == 0] == [4, 8] and ages[30] == 132 and ages[31] == 136 == 11+125 and 125 <= 128

# our own calendar
assert F(97, 400) == F(2425, 10000) and round(years(97, 400)) == 3333 and years(97, 400) < years(8, 33)
assert F(97, 400) > F(8, 33) > x
# not quite true: a year from spring to spring has 365.2424 days
s = F(2424, 10000); assert abs(s-F(8, 33)) < abs(s-F(31, 128)) and all(abs(s-F(8, 33)) < abs(s-F(round(s*q), q)) for q in range(1, 131) if q % 33)
# puzzles
assert F(24, 99) == F(8, 33)
assert 3*5-2*7 == 1 and [(p, q) for q in range(1, 20) for p in range(q) if F(2, 5) < F(p, q) < F(3, 7)][:2] == [(5, 12), (7, 17)] and (2+3, 5+7) == (5, 12)
# the card: gears for Venus
assert all(1151 % k for k in range(2, 34)) and 462 == 2*3*7*11 and 289 == 17*17 and abs(F(289, 462)-F(720, 1151)) < F(1, 100000)
print('T1 7.4 ok')
