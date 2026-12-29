"""Every number of A1 5.6 that a reader can check. Rows are files, columns are handles."""
from fractions import Fraction as F
from itertools import product

A = ((1, 2, 3), (2, 4, 6))


def mul(M, x):
    return tuple(sum(a*b for a, b in zip(row, x, strict=True)) for row in M)


def T(M):
    return tuple(zip(*M, strict=True))


def rank(rows):
    M, r = [[F(x) for x in row] for row in rows], 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(r+1, len(M)):
            f = M[i][c]/M[r][c]
            M[i] = [x-f*y for x, y in zip(M[i], M[r], strict=True)]
        r += 1
    return r


def rooms(M):
    r = rank(M); assert r == rank(T(M))
    return r, len(M[0])-r, r, len(M)-r


assert (mul(A, (1, 0, 0)), mul(A, (0, 1, 0)), mul(A, (0, 0, 1))) == ((1, 2), (2, 4), (3, 6))
assert mul(A, (5, -1, 2)) == (9, 18)                                         # Oliver's wild setting
for x in product(range(-4, 5), repeat=3):
    t = mul(A, x); assert t[1] == 2*t[0] and mul(((-2, 1),), t) == (0,)       # the gauge says nought on each piece
for s in ((-2, 1, 0), (-3, 0, 1), (-1, -1, 1), (-5, 1, 1)): assert mul(A, s) == (0, 0)
assert tuple(a+b for a, b in zip((-2, 1, 0), (-3, 0, 1), strict=True)) == (-5, 1, 1)
assert rank(((-2, 1, 0), (-3, 0, 1))) == 2 and rooms(A) == (1, 2, 1, 1)
assert mul(((-2, 1),), (1, 1)) == (-1,)                                       # the shape that Edmund wants
assert mul(A, (1, 2, 3)) == (14, 28)                                          # the setting on the wall is heard
# the big table, the play and the puzzles
B4 = ((1, 0, 0, 1, 0, 1), (0, 1, 0, 1, 1, 0), (0, 0, 1, 0, 1, 1), (1, 1, 1, 2, 2, 2))
assert rooms(B4) == (3, 3, 3, 1)
assert rooms(((1, 0, 1), (0, 1, 1))) == (2, 1, 2, 0) and rooms(((0, 0, 0), (0, 0, 0))) == (0, 3, 0, 2)
B5 = tuple(tuple(int(i == j) if i < 3 else 0 for j in range(7)) for i in range(5))
assert rooms(B5) == (3, 4, 3, 2)
assert rooms(((1, 1), (1, 1))) == (1, 1, 1, 1) and mul(((1, 1), (1, 1)), (1, -1)) == (0, 0)
# the shop at home: an apple 1, a bun 2, a cheese 3; the second till asks for double
assert mul(A, (4, 1, 0)) == mul(A, (1, 1, 1)) == (6, 12)
# the evening: 9 keys, 7 ordinary hollows. With all five harbour keys, or all four hill keys, the silver key is a copy
H = ((2, 1, 0, 0, 0, 0, 0, 0), (-1, 0, 0, 0, 0, 0, 0, 0), (0, 0, 2, 1, 0, 0, 0, 0), (0, 0, 1, 1, 1, 0, 0, 0), (0, 0, 0, 1, 1, 0, 0, 0))
U = ((1, 3, 0, 2, 1, 1, 0, 0), (1, 3, 0, 2, 1, 0, 1, 0), (-1, -3, 0, -2, -1, 0, 0, 1), (0, 0, 0, 0, 0, 1, 1, 1))
S = (1, 3, 0, 2, 1, 0, 0, 0)
assert rank((*H, S)) == rank(H) == 5 and rank((*U, S)) == rank(U) == 4 and rank((*H[:2], S)) == 3
print('ok')
