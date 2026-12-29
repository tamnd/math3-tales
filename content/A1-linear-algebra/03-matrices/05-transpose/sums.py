"""Every number of A1 3.5 that a reader can check. Plates are lists of rows; mul(A, B) is the usual product."""
from itertools import product


def mul(a, b):
    return [[sum(x*y for x, y in zip(r, c, strict=True)) for c in zip(*b, strict=True)] for r in a]


def flip(a):
    """The mirror in the diagonal: rows become columns."""
    return [list(c) for c in zip(*a, strict=True)]


Q, S, HALF, BACK, LEAN = [[0, -1], [1, 0]], [[2, 0], [0, 1]], [[.5, 0], [0, 1]], [[0, 1], [-1, 0]], [[1, 1], [0, 1]]
row, col = [[0, 4]], [[0], [4]]

# the village and the castle read the same plate
assert mul(Q, col) == [[-4], [0]] and mul(row, Q) == [[4, 0]] and mul(mul(row, Q), S) == [[8, 0]]
assert flip(Q) == [[0, 1], [-1, 0]] == BACK and mul(row, flip(Q)) == [[-4, 0]] and flip(S) == S

# two plates in one line
SQ = mul(S, Q)
assert SQ == [[0, -2], [1, 0]] and mul(SQ, col) == [[-8], [0]]
wrong, right = mul(flip(S), flip(Q)), mul(flip(Q), flip(S))
assert wrong == [[0, 2], [-1, 0]] and mul(row, S) == [[0, 4]] and mul(row, wrong) == [[-4, 0]]
assert right == [[0, 1], [-2, 0]] == flip(SQ) and mul(row, right) == [[-8, 0]]

# the shopping list, the dot product, and the roads
L = [[12, 8, 15], [10, 14, 9]]
assert flip(L) == [[12, 10], [8, 14], [15, 9]] and flip(flip(L)) == L
assert mul([[2, 3]], [[4], [5]]) == [[23]]
D = [[0, 3, 4, 7], [3, 0, 2, 4], [4, 2, 0, 3], [7, 4, 3, 0]]
assert D == flip(D) and D[0][3] == D[0][1]+D[1][3] == D[0][2]+D[2][3] == 7
assert all(D[i][j] <= D[i][k]+D[k][j] for i in range(4) for j in range(4) for k in range(4))
M = [[0, 1], [1, 0]]
assert mul(S, M) == [[0, 2], [1, 0]] != flip(mul(S, M))

# the word squares of the experiment
for words in (('BIT', 'ICE', 'TEN'), ('BAN', 'ANH', 'NHA'), ('ROTAS', 'OPERA', 'TENET', 'AREPO', 'SATOR')):
    assert flip([list(w) for w in words]) == [list(w) for w in words]

# puzzles
assert [flip(m) == m for m in (M, [[3, -1], [0, 2]], [[1, 0], [0, 0]], [[2, 1], [1, 3]])] == [True, False, True, True]
assert flip([[3, -1], [0, 2]]) == [[3, 0], [-1, 2]]
LQ = mul(LEAN, Q)
assert LQ == [[1, -1], [1, 0]] and flip(LQ) == [[1, 1], [-1, 0]] == mul(flip(Q), flip(LEAN))
assert mul([[2, 3]], flip(LQ)) == [[-1, 2]] and mul(LQ, [[2], [3]]) == [[-1], [2]]
A = [[1, 2, 3], [4, 5, 6]]
assert mul(A, flip(A)) == [[14, 32], [32, 77]]

# the play: which of the eight ways of laying two plates give the mirror of the village line b a
def ways(a, b, swap=(False, True)):
    goal, out = flip(mul(b, a)), []
    for fa, fb, s in product((False, True), (False, True), swap):
        p, q = flip(a) if fa else a, flip(b) if fb else b
        if mul(*((p, q) if s else (q, p))) == goal: out.append((fa, fb, s))
    return out


assert ways(Q, S) == [(True, False, True), (True, True, True)]
assert ways(HALF, BACK) == [(False, True, True), (True, True, True)]
assert ways(LEAN, Q) == [(True, True, True)]
assert len(ways(S, [[1, 0], [0, 3]])) == 8 and ways(Q, S, (False,)) == []
print('3.5 ok')
