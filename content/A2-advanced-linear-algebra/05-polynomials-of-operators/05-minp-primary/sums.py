"""Check the numbers of tale 5.5: the factors, the slips that open one room, seven or eight, the example of the book and the puzzles."""
from itertools import product


def mul(p, q):
    r = [0]*(len(p)+len(q)-1)
    for i in range(len(p)):
        for j in range(len(q)):
            r[i+j] += p[i]*q[j]
    return r


def rest(p, f):
    """The rest of p after division by f. The last number of f is 1. Jars go from the lowest to the highest."""
    p = list(p)
    while len(p) >= len(f):
        c = p[-1]
        for i in range(len(f)):
            p[len(p)-len(f)+i] -= c*f[i]
        p.pop()
    return p+[0]*(len(f)-1-len(p))


def mm(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def one(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def put(p, A):
    n = len(A); P, S = one(n), [[0]*n for _ in range(n)]
    for c in p:
        S = [[S[i][j]+c*P[i][j] for j in range(n)] for i in range(n)]; P = mm(P, A)
    return S


# the cake inside the recipe
T3, Q, D = [0, 0, 0, 1], [1, 0, 1], [1, 1, 1]
assert mul(Q, D) == [1, 1, 2, 1, 1] and mul(T3, mul(Q, D)) == [0, 0, 0, 1, 1, 2, 1, 1]
# the trainer of tale 5.3 with the start 1, 0, 1: slip 0 and slip 2 open the room of the third dial
T = [[0, -1, 0], [1, 0, 0], [0, 0, 0]]
P = put([1, 0, 1], T); assert P == [[0, 0, 0], [0, 0, 0], [0, 0, 1]] and mm(P, P) == P
# the slips for the three rooms: 1 in the own room and 0 in the two others
quarter, third = [0, 0, 0, 1, 1, 1], [0, 0, 0, 1, 1, 1, 1]
first = [1, 0, 0, -2, -2, -2, -1]
assert mul(T3, D) == quarter and mul(T3, Q) == [0, 0, 0, 1, 0, 1] and rest(mul(T3, Q), D) == [0, -1]
for r, own in ((first, T3), (quarter, Q), (third, D)):
    for f in (T3, Q, D):
        assert rest(r, f) == [int(f is own and i == 0) for i in range(len(f)-1)]
s = [a+b+c for a, b, c in zip(first, quarter+[0], third, strict=True)]
assert s == [1, 0, 0, 0, 0, 0, 0]
# the same with an own model, and after a change of the axes, so that no room lies on the dials
B = [[0]*8 for _ in range(8)]
B[0][1] = B[1][2] = 1; B[4][5], B[5][4], B[6][7], B[7][6], B[7][7] = -1, 1, -1, 1, -1
S, U = one(8), one(8)
for i, j, c in ((0, 4, 1), (3, 6, -1), (5, 1, 1), (7, 2, 1), (2, 5, -1), (6, 0, 1), (4, 3, 1)):
    E, F = one(8), one(8); E[i][j], F[i][j] = c, -c; S, U = mm(S, E), mm(F, U)
assert mm(S, U) == one(8)
N = mm(mm(S, B), U); Z = [[0]*8 for _ in range(8)]
parts = [put(r, N) for r in (first, quarter, third)]
assert all(mm(p, p) == p for p in parts) and [sum(p[i][i] for i in range(8)) for p in parts] == [4, 2, 2]
assert put(mul(T3, mul(Q, D)), N) == Z and put(mul([0, 0, 1], mul(Q, D)), N) != Z
P2 = put([0, 0, 0, 1], N)
assert mm(P2, parts[0]) == Z and mm(P2, parts[2]) == parts[2] and put([0]*4+[1], N) != Z
# the breath
assert 93-3-3 == 87
# the example of the handbook and the puzzles
A = [[4, -2], [1, 1]]
assert mul([-2, 1], [-3, 1]) == [6, -5, 1] and put([6, -5, 1], A) == [[0, 0], [0, 0]]
E1, E2 = put([3, -1], A), put([-2, 1], A)
assert E1 == [[-1, 2], [-1, 2]] and E2 == [[2, -2], [1, -1]] and mm(E1, E2) == [[0, 0], [0, 0]]
assert mm(A, [[1], [1]]) == [[2], [2]] and mm(A, [[2], [1]]) == [[6], [3]]
assert mm(E1, [[3], [2]]) == [[1], [1]] and mm(E2, [[3], [2]]) == [[2], [1]]
C = [[1, 1], [0, 2]]
assert put([2, -1], C) == [[1, -1], [0, 0]] and put([-1, 1], C) == [[0, 1], [0, 1]]
assert mul([0, 1], mul([-1, 1], [1, 1])) == [0, -1, 0, 1] and rest([1, 0, -1], [0, 1]) == [1] and rest([1, 0, -1], [-1, 1]) == [0]
# the play: only one choice works for each job, with numbers from -3 to 3
found = {}
for c in product(range(-3, 4), repeat=5):
    r = [c[0], 0, 0]+list(c[1:]); v = (c[0], tuple(rest(r, Q)), tuple(rest(r, D)))
    if v in ((0, (1, 0), (0, 0)), (0, (0, 0), (1, 0)), (1, (0, 0), (0, 0))):
        found.setdefault(v, []).append(c)
assert sorted(sum(found.values(), [])) == [(0, 1, 1, 1, 0), (0, 1, 1, 1, 1), (1, -2, -2, -2, -1)]
print('5.5 ok')
