"""The numbers of A1 5.7: the ten keys, the two sides and the full box."""
from fractions import Fraction as F
from itertools import combinations, permutations

THOMAS, WILLIAM = (2, 1, 0, 0, 0, 0, 0, 0), (-1, 0, 0, 0, 0, 0, 0, 0)
NELL, ELEANOR, SORREL = (0, 0, 2, 1, 0, 0, 0, 0), (0, 0, 1, 1, 1, 0, 0, 0), (0, 0, 0, 1, 1, 0, 0, 0)
BAKER = (0, 0, 3, 2, 1, 0, 0, 0)
CROSSING, FIELD, SHED, HENRY = (1, 3, 0, 2, 1, 1, 0, 0), (1, 3, 0, 2, 1, 0, 1, 0), (-1, -3, 0, -2, -1, 0, 0, 1), (0, 0, 0, 0, 0, 1, 1, 1)
STAR = (1, 3, 0, 2, 1, 0, 0, 0)
HARBOUR, HILL = [THOMAS, WILLIAM, NELL, ELEANOR, SORREL], [CROSSING, FIELD, SHED, HENRY]


def rank(rows):
    m, r = [[F(x) for x in v] for v in rows], 0
    for c in range(len(m[0]) if m else 0):
        p = next((i for i in range(r, len(m)) if m[i][c]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(len(m)):
            if i != r and m[i][c]:
                f = m[i][c]/m[r][c]
                m[i] = [a-f*b for a, b in zip(m[i], m[r], strict=True)]
        r += 1
    return r


def mix(ws, ks):
    return tuple(sum(w*k[i] for w, k in zip(ws, ks, strict=True)) for i in range(len(ks[0])))


# the tune: the hill makes the silver key, and the harbour makes it too
assert CROSSING[:5] == FIELD[:5] == STAR[:5] == tuple(-x for x in SHED[:5]) and HENRY[:5] == (0,)*5
assert mix((1, 1, 1), HILL[:3]) == mix((1, 1), (STAR, HENRY))
assert mix((1, 1, 1, -1), HILL) == STAR
assert mix((3, 5, 1, -2, 3), HARBOUR) == STAR
# 5 + 4 - 1 = 8, and the shared part is the line of the silver key
assert (rank(HARBOUR), rank(HILL), rank(HARBOUR+HILL)) == (5, 4, 8)
assert rank(HARBOUR+[STAR]) == 5 and rank(HILL+[STAR]) == 4
# with Thomas's and William's keys alone the silver key is new (Wednesday); any single key of a side can stay out for it
assert rank([THOMAS, WILLIAM, STAR]) == 3
assert all(rank([STAR]+[k for k in side if k != out]) == len(side) for side in (HARBOUR, HILL) for out in side)
BOX = [WILLIAM, NELL, ELEANOR, SORREL, STAR, CROSSING, FIELD, SHED]
assert rank(BOX) == 8 and all(rank(BOX[:i+1]) == i+1 for i in range(8))
# nine keys never go in, in whatever order one side comes first: 5 + 3 or 4 + 4
assert all(rank(HARBOUR+list(h)) == 8 for h in combinations(HILL, 3))
assert all(rank(HILL+list(h)) == 8 for h in combinations(HARBOUR, 4))
# so without the star one of the nine stays out and there are eight keys, but only seven plain hollows
# Thomas's door from the box: a third of a turn of the star, and so on
assert mix((F(1, 3), F(-5, 3), F(-1, 3), F(2, 3), -1), (STAR, WILLIAM, NELL, ELEANOR, SORREL)) == THOMAS
assert mix((-1, 1, 1, 1), (STAR, CROSSING, FIELD, SHED)) == HENRY
# the list in the lid (5.5), read with the hollows from the left to the right
assert mix((0, 1, 1, 0, 0, 0, 0, 0), BOX) == BAKER
assert mix((0, 0, 0, 0, -1, 1, 1, 1), BOX) == HENRY
assert mix((0, 0, 0, 0, 1, 0, 0, 0), BOX) == STAR

# the mathematics
E1, E2, E3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
for U, W, s, d in (([E1, E2], [E1, E3], 3, 1), ([E1], [E1], 1, 1), ([E1], [E2], 2, 0), ([E1, E2], [E3], 3, 0)):
    assert rank(U+W) == s == rank(U)+rank(W)-d
assert 7+7-10 == 4 and 5+4-2 == 7 and 2+2-3 == 1
# puzzle 3: the planes of (1,0,0), (0,1,1) and of (1,1,1), (0,0,1) share the line of (1,1,1)
P, Q, D = [(1, 0, 0), (0, 1, 1)], [(1, 1, 1), (0, 0, 1)], (1, 1, 1)
assert rank(P+Q) == 3 and rank(P+[D]) == rank(Q+[D]) == 2
# three different lines in one plane: each two share only nought, and the sum is 2 and not 3
L = [(1, 0), (0, 1), (1, 1)]
assert all(rank(list(p)) == 2 for p in combinations(L, 2)) and rank(L) == 2 and len(list(permutations(L))) == 6
print('ok')
