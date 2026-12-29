"""Check the numbers of tale 5.6: the plates of the drawer, their factors and single directions, the two lamps and the puzzles."""
from fractions import Fraction
from itertools import product
from math import gcd


def mm(A, B, m=0):
    R = [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
    return [[x % m for x in r] for r in R] if m else R


def less(A, a, m=0):
    """The plate of the factor t - a."""
    R = [[A[i][j]-a*(i == j) for j in range(len(A))] for i in range(len(A))]
    return [[x % m for x in r] for r in R] if m else R


def through(A, roots, m=0):
    n = len(A); R = [[int(i == j) for j in range(n)] for i in range(n)]
    for a in roots:
        R = mm(R, less(A, a, m), m)
    return R


def lines(A, r=6):
    """The single directions with whole numbers up to r, one for each line."""
    L = set()
    for x, y in product(range(-r, r+1), repeat=2):
        if gcd(x, y) == 1 and (x > 0 or (x == 0 and y > 0)):
            u, v = A[0][0]*x+A[0][1]*y, A[1][0]*x+A[1][1]*y
            if u*y == v*x:
                L.add((x, y))
    return L


def quiet(R):
    return not any(any(r) for r in R)


CHAIRS, SUM, SLIDE, TURN = [[0, 1], [1, 0]], [[2, 1], [1, 2]], [[1, 1], [0, 1]], [[0, -1], [1, 0]]
# the chairs and the second plate: two single directions, and each factor once
assert mm(CHAIRS, [[5], [2]]) == [[2], [5]] and lines(CHAIRS) == lines(SUM) == {(1, 1), (1, -1)}
assert quiet(through(CHAIRS, [1, -1])) and not quiet(through(CHAIRS, [1])) and not quiet(through(CHAIRS, [-1]))
assert mm(SUM, [[1], [1]]) == [[3], [3]] and mm(SUM, [[1], [-1]]) == [[1], [-1]] and quiet(through(SUM, [1, 3]))
# the third plate: one direction only, and the factor twice
assert lines(SLIDE, 40) == {(1, 0)} and less(SLIDE, 1) == [[0, 1], [0, 0]] and quiet(through(SLIDE, [1, 1]))
# the others: a projection, the laziest plate, 2 5 / 0 2, the quarter turn
P = [[-1, 2], [-1, 2]]
assert mm(P, P) == P and quiet(through(P, [0, 1])) and quiet(less([[3, 0], [0, 3]], 3))
assert quiet(through([[2, 5], [0, 2]], [2, 2])) and not quiet(less([[2, 5], [0, 2]], 2)) and lines([[2, 5], [0, 2]], 20) == {(1, 0)}
assert not lines(TURN, 20) and mm(TURN, TURN) == [[-1, 0], [0, -1]] and quiet(through(TURN, [1j, -1j]))
# two lamps: three ways in which something is lit, and only one of them stays
lit = [(1, 0), (0, 1), (1, 1)]
assert [v for v in lit if (v[1], v[0]) == v] == [(1, 1)] and less(CHAIRS, 1, 2) == less(CHAIRS, -1, 2) != [[0, 0], [0, 0]]
assert quiet(through(CHAIRS, [1, 1], 2)) and quiet(through(CHAIRS, [1, -1], 2))
assert 19+11+1 == 31 and 31-3 == 28
# the first room of Number Eight: if one beat were enough there, t would be in the recipe once
STAIR = [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
assert not quiet(mm(STAIR, STAIR)) and quiet(mm(STAIR, mm(STAIR, STAIR)))
# the puzzles
A = [[1, 2], [3, 4]]; A2 = mm(A, A)
assert all(A2[i][j]-5*A[i][j]-2*(i == j) == 0 for i in range(2) for j in range(2)) and Fraction(5, 2)**2 == Fraction(25, 4) != -2
B = [[1, 1], [0, 2]]
assert lines(B) == {(1, 0), (1, 1)} and quiet(through(B, [1, 2])) and mm(B, [[1], [1]]) == [[2], [2]]
# the play: the shortest choice of the factors t + 1, t, t - 1 and t - 3, each up to two times
for M, m, n in ((CHAIRS, 0, 2), (SUM, 0, 2), (SLIDE, 0, 2), (P, 0, 2), (CHAIRS, 2, 2)):
    good = [c for c in product(range(3), repeat=4) if sum(c) and quiet(through(M, [a for a, k in zip((-1, 0, 1, 3), c, strict=True) for _ in range(k)], m))]
    assert min(sum(c) for c in good) == n and (m or len([c for c in good if sum(c) == n]) == 1)
print('5.6 ok')
