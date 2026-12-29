"""Check the numbers of tale 3.7: the bed of the channel, the mean, the three lookout recipes, their areas, the cubic, the quartic and the puzzles."""
from fractions import Fraction as F
from math import comb


def mul(p, q):
    r = [F(0)]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i+j] += a*b
    return r


def add(*ps):
    n = max(map(len, ps))
    return [sum((F(p[i]) for p in ps if i < len(p)), F(0)) for i in range(n)]


by = lambda c, p: [F(c)*a for a in p]
at = lambda p, x: sum((a*F(x)**i for i, a in enumerate(p)), F(0))
area = lambda p, b=6: sum((a*F(b)**(i+1)/(i+1) for i, a in enumerate(p)), F(0))
X = lambda t: [F(-t), F(1)]


def lookouts(ts):
    """The recipe of each lookout: one at its own place, nought at the others."""
    out = []
    for i, t in enumerate(ts):
        p = [F(1)]
        for k, s in enumerate(ts):
            if k != i:
                p = by(F(1, t-s), mul(p, X(s)))
        out.append(p)
    return out


rule = lambda p: at(p, 0)+4*at(p, 3)+at(p, 6)
BED = [F(1), F(2), F(-1, 3)]
# the posts, the mean, the straight boards, and the water
assert [at(BED, x) for x in (0, 3, 6)] == [1, 4, 1] and area(BED) == rule(BED) == 18
assert F(1+4+1, 3)*6 == 12 and 2*3*F(1+4, 2) == 15
assert F(3, 2)*1+3*4+F(3, 2)*1 == 15
# flat bed and slanting bed: the mean is right
for p in ([F(1)], [F(0), F(1, 3)]):
    assert (at(p, 0)+at(p, 3)+at(p, 6))*2 == area(p) == rule(p) == 6
# one for its own, nought for the rest
L = lookouts((0, 3, 6))
assert [[at(p, t) for t in (0, 3, 6)] for p in L] == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
assert L[0] == by(F(1, 18), mul(X(3), X(6))) and L[1] == by(F(-1, 9), mul(X(0), X(6))) and L[2] == by(F(1, 18), mul(X(0), X(3)))
assert at(mul(X(3), X(6)), 0) == 18 and 3*(6-3) == 9
assert [area(p) for p in L] == [1, 4, 1] and add(*L) == [1, 0, 0]
# Archimedes: the triangle and a third of it more
assert F(6*1, 2)*(1+F(1, 3)) == 4 and 6-4 == 2
# the sandbank lies between the middle and the far wall
assert at(L[0], F(9, 2)) == F(-1, 8) and all(at(L[0], F(k, 10)) < 0 for k in range(31, 60))
# the bed is put together from the three, and the test one pace from the wall
assert add(L[0], by(4, L[1]), L[2]) == BED
assert [at(p, 1) for p in L] == [F(5, 9), F(5, 9), F(-1, 9)] and at(BED, 1) == F(8, 3)
# the evening: one mark more
assert rule([3-1, 2, F(-1, 3)]) == 24 and [at([2, 2, F(-1, 3)], x) for x in (0, 3, 6)] == [2, 5, 2]
# degree three is a present, degree four is not
C = mul(mul(X(0), X(3)), X(6))
assert area(C) == 0 == rule(C)
for k in range(4):
    p = [F(0)]*k+[F(1)]
    assert area(p) == rule(p)
Q = by(F(1, 27), mul(mul(X(0), by(-1, X(6))), mul(X(3), X(3))))
assert rule(Q) == 0 and area(Q) == F(12, 5) and max(at(add(BED, Q), F(k, 10)) for k in range(61)) < 5
assert rule([0, 0, 0, 0, 1]) != area([0, 0, 0, 0, 1])
# on the piece from 0 to 1 the weights are 1/6, 2/3, 1/6, and x^4 fails
M = [area([F(c)*6**i for i, c in enumerate(p)], 1) for p in L]
assert M == [F(1, 6), F(2, 3), F(1, 6)] and M[1]*F(1, 16)+M[2] == F(5, 24) != F(1, 5)
# equal distances: up to eight lookouts all weights are above nought, with nine there are some below
w = lambda n: [area(p, n) for p in lookouts(tuple(range(n+1)))]
assert all(min(w(n)) > 0 for n in range(1, 8)) and min(w(8)) < 0 and sum(v < 0 for v in w(8)) == 3
# puzzles
assert 3+4*2+1 == 12 == 0+4*3+0
A = lookouts((0, 1))
assert [at(p, 2) for p in A] == [-1, 2] and -3+2*8 == 13 == at([3, 5], 2)
say = lambda g, v: sum(a*b for a, b in zip(g, v, strict=True))
G = [(1, 2, -1), (-2, -4, 2), (1, 2, 1)]
assert tuple(-2*a for a in G[0]) == G[1] and all(say(g, (2, -1, 0)) == 0 for g in G)
assert say(G[0], (1, 0, 1)) == say(G[1], (1, 0, 1)) == 0 and say(G[2], (1, 0, 1)) == 2
# the postcard: nine lookouts on a square field
assert 4*4 == 16*1*1 and comb(3, 1)**2 == 9
# the wall
assert 2+3+8 == 13 and 400-1-13 == 386
print('sums of 3.7: ok')
