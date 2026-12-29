"""Checks every number of T1 7.3."""
from fractions import Fraction as F
from math import hypot, pi, sqrt


def fractions(a):
    p, q, out = (1, a[0]), (0, 1), [(a[0], 1)]
    for k in a[1:]:
        p, q = (p[1], k*p[1]+p[0]), (q[1], k*q[1]+q[0]); out.append((p[1], q[1]))
    return out


r2 = sqrt(2)
# the strips of the two rings: the small ring is 4 metres long
a, b, rests, counts = 4*r2, 4.0, [], []
for _ in range(7): k = int(a//b); counts.append(k); a, b = b, a-k*b; rests.append(round(100*b, 1))
assert counts == [1, 2, 2, 2, 2, 2, 2] and rests == [165.7, 68.6, 28.4, 11.8, 4.9, 2.0, .8]
assert round(400*r2) == 566 and 1.2 < 4/pi < 1.3                       # the plate has a side of 1.27 m

# the fold: square A B C D with side 1, B falls on E on the diagonal A C, the crease meets B C in F
A, B, C = (0, 1), (1, 1), (1, 0)
E = (A[0]+1/r2, A[1]-1/r2); G = (1, 1-(r2-1))
assert abs(hypot(E[0]-G[0], E[1]-G[1])-(r2-1)) < 1e-12 and abs(hypot(E[0]-C[0], E[1]-C[1])-(r2-1)) < 1e-12
assert abs((E[0]-G[0])*(E[0]-C[0])+(E[1]-G[1])*(E[1]-C[1])) < 1e-12   # a right angle at E: the tip is half a square
assert abs((1-(r2-1))/(r2-1)-r2) < 1e-12                                # and its diagonal is C F

# Night goes q rounds and is on the noon line; Day needs one day for a round
f = fractions([1]+[2]*11)
assert f[:8] == [(1, 1), (3, 2), (7, 5), (17, 12), (41, 29), (99, 70), (239, 169), (577, 408)]
assert [p for p, q in f[8:]] == [1393, 3363, 8119, 19601]
gap = [400*(q*r2-p) for p, q in f]                                    # in centimetres on the ring of Day; minus: Day is not there yet
assert [round(g) for g in gap[1:6]] == [-69, 28, -12, 5, -2]
assert all((g > 0) == (n % 2 == 0) for n, g in enumerate(gap)) and .35 > abs(gap[7]) > .34
assert abs(abs(gap[11])-.0102) < .0002                                 # a tenth of a millimetre
best = 9.0; rec = []
for q in range(1, 14000):
    d = abs(q*r2-round(q*r2))
    if d < best: best = d; rec.append(round(q*r2))
assert rec == [p for p, q in f]
assert round(19601/365.2422, 1) == 53.7 and round(r2*24) == 34
nxt = 2*19601+8119
assert nxt == 47321 and 129 < nxt/365.2422 < 130 and 39 < nxt/365.2422-90 < 40
for n in range(11):
    p, q = f[n]; assert abs(r2-p/q) < 1/(q*f[n+1][1]) and p*p-2*q*q == (-1)**(n+1)
assert (7*7, 2*5*5) == (49, 50)

# the sheet of paper, A4
x, y, c = 297, 210, []
while y: c.append((x//y, x % y)); x, y = y, x % y
assert c == [(1, 87), (2, 36), (2, 15), (2, 6), (2, 3), (2, 0)] and F(297, 210) == F(99, 70)
# puzzles
assert fractions([2, 4, 4, 4]) == [(2, 1), (9, 4), (38, 17), (161, 72)] and 161**2 == 25921 == 5*72**2+1 and 38**2 == 1444 == 5*17**2-1
assert 9**2 == 81 == 5*4**2+1
# the card of Cataldi
s = sqrt(18); assert F(17, 4) > s > F(140, 33) and F(577, 136) > s and F(577, 136)-F(1, 40000) < s
g = [F(4)+F(2, 8)]
for _ in range(2): g.append(4+F(2)/(4+g[-1]))
assert g == [F(17, 4), F(140, 33), F(577, 136)]
print('T1 7.3 ok')
