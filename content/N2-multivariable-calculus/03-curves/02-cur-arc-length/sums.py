"""The numbers of N2 3.2. The Long Bend is (3t^2, 3t-t^3) for t from -1 to 1, in lengths of 100 metres."""
from itertools import combinations
from math import hypot, isclose, sqrt

M = 100


def bend(t): return 3*t*t, 3*t-t**3


def speed(t): return hypot(6*t, 3-3*t*t)


def rope(T):
    """Metres of rope through the pegs at the times T."""
    P = [bend(t) for t in T]
    return M*sum(hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(P, P[1:], strict=False))


def away(T, n=200):
    """The largest distance from the path to the piece of rope beside it, in metres."""
    worst = 0
    for a, b in zip(T, T[1:], strict=False):
        A, B = bend(a), bend(b); d = hypot(B[0]-A[0], B[1]-A[1])
        for i in range(n+1):
            p = bend(a+(b-a)*i/n)
            worst = max(worst, abs((B[0]-A[0])*(p[1]-A[1])-(B[1]-A[1])*(p[0]-A[0]))/d)
    return M*worst


def even(n): return [-1+2*k/n for k in range(n+1)]


assert bend(-1) == (3, -2) and bend(1) == (3, 2) and bend(0) == (0, 0)
table = [(n, rope(even(n)), away(even(n))) for n in (1, 2, 4, 8, 16, 32)]
assert [round(r) for _, r, _ in table] == [400, 721, 780, 795, 799, 800]
assert [round(a) for _, _, a in table[:4]] == [300, 73, 19, 5]
assert round(table[4][2], 1) == 1.2 and round(100*table[5][2]) == 29 and round(table[5][1], 1) == 799.7
assert all(a[1] < b[1] < 800 for a, b in zip(table, table[1:], strict=False))
assert len(even(8)) == 9 and len(even(32)) == 33           # pegs with both ends

# the speed has no root in it, and the sum of the speeds is 8
assert all(isclose(speed(t), 3+3*t*t) for t in even(50))
assert (3+1)-(-3-1) == 8 and 3*2 == 6 and 6+2 == 8

# the squares of Edmund: 3 to the left, 3 back, 4 up
for n in (4, 16, 400):
    P = [bend(t) for t in even(n)]
    assert isclose(sum(abs(b[0]-a[0])+abs(b[1]-a[1]) for a, b in zip(P, P[1:], strict=False)), 10)
assert 1000/10 == 100 and 800/10 == 80 and 1000-800 == 200   # ten metres of rope weigh one kilo

# the mule: from half past three to sixteen minutes to four, a metre in a second and never more
assert (60-16-30)*60*1 == 840 > 800

# the play: pegs at -1 + k/20
G = [-1+k/20 for k in range(41)]
one = sorted(((rope((-1, t, 1)), k) for k, t in enumerate(G[1:-1], 1)), reverse=True)
assert one[0][1] == 20 and round(one[0][0]) == 721 and one[1][0] < 720.5
three = [c for c in combinations(range(1, 40), 3) if rope((-1, *(G[k] for k in c), 1)) >= 780]
assert (10, 20, 30) in three and len(three) == 12
four = [c for c in combinations(range(1, 40), 4) if c[0] < 14 and c[3] > 26 and away((-1, *(G[k] for k in c), 1), 20) < 13]
assert four == [(8, 16, 24, 32)], four
assert round(away((-1, G[8], G[16], G[24], G[32], 1))) == 12
assert round(rope(G), 1) == 799.8 and rope(G) < 801

# the puzzles
par = [(x, x*x) for x in (0, 1, 2)]; fine = [(x/2, x*x/4) for x in range(5)]
def way(P): return sum(hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(P, P[1:], strict=False))
assert round(way(par), 2) == 4.58 and round(way(fine), 2) == 4.63 and 2+4 == 6
assert round(2*(2*sqrt(2)-1), 2) == 3.66
T = [k/20000 for k in range(20001)]
assert isclose(way([(3*t*t, 2*t**3) for t in T]), 2*(2*sqrt(2)-1), rel_tol=1e-6)
assert round(100*sqrt(2)) == 141
# the postcard: without a new peg
assert round(795.09+(795.09-780.29)/3) == 800
print('N2 3.2: all numbers are right')
