"""Check the numbers of tale 3.4: five gauges that always show nought, and the room that they describe."""
from fractions import Fraction as F
from itertools import combinations, product

N = [(1, -1, 0), (0, 1, -1), (1, 0, -1), (2, -1, -1), (1, -2, 1)]
say = lambda g, p: sum(a*b for a, b in zip(g, p, strict=True))


def rank(rows):
    m, r = [[F(x) for x in q] for q in rows], 0
    for c in range(3):
        p = next((i for i in range(r, len(m)) if m[i][c]), None)
        if p is not None:
            m[r], m[p] = m[p], m[r]
            m = m[:r+1]+[[x-y*q[c]/m[r][c] for x, y in zip(q, m[r], strict=True)] for q in m[r+1:]]
            r += 1
    return r


C = list(product(range(-2, 3), repeat=3))
left = lambda s: [p for p in C if all(say(g, p) == 0 for g in s)]

# the room is the line of 1, 1, 1; the five are nought there, and two of them say everything, whichever two
assert all(sum(g) == 0 and all(say(g, (t, t, t)) == 0 for t in range(-9, 10)) for g in N)
assert rank(N) == 2 and all(rank(p) == 2 for p in combinations(N, 2)) and left(N) == [(t, t, t) for t in range(-2, 3)]
assert [a+b for a, b in zip(N[0], N[1], strict=True)] == list(N[2])
assert [a+b for a, b in zip(N[0], N[2], strict=True)] == list(N[3]) and [a-b for a, b in zip(N[0], N[1], strict=True)] == list(N[4])
assert len(C) == 125 and len(left(N[:1])) == 25 and len(left(N[:2])) == len(left(N)) == 5
# the others: with the shaft on 4 and on 5
O = [(1, 1, 1), (2, 1, 0), (1, 0, 0), (0, 3, -1)]
assert [say(g, (4, 4, 4)) for g in O] == [12, 12, 4, 8] and [say(g, (5, 5, 5)) for g in O] == [15, 15, 5, 10]
assert all(say(g, (5, 5, 5))-say(g, (4, 4, 4)) == sum(g) for g in O) and 5+11 == 16
# room and list together are three
for s in ([], N[:1], N[:2], [*N[:2], (1, 1, 1)]):
    assert 3-rank(s) + rank(s) == 3 and len(left(s)) == 5**(3-rank(s))
# the second and the third room of the play
B = [(1, -1, 0), (-2, 2, 0), (0, 0, 1), (1, -1, 1)]
assert rank(B) == 2 and [rank(p) for p in combinations(B, 2)].count(1) == 1 and rank([B[0], B[1]]) == 1 and left(B) == [(t, t, 0) for t in range(-2, 3)]
D = [(1, 1, 0), (0, 1, 1), (1, 0, -1), (1, 0, 1), (1, 1, 1)]
assert rank(D) == 3 and rank(D[:3]) == 2 and [q for q in combinations(range(5), 3) if rank([D[i] for i in q]) == 2] == [(0, 1, 2)]
assert all(rank(p) == 2 for p in combinations(D, 2))
# puzzles
assert sum((3, -1, -2)) == 0 and say((2, 2, -3), (5, 5, 5)) == 5
assert say((1, 1, -1), (1, 2, 3)) == 0 and left([(1, 1, -1), (1, -1, 0)]) == [(t, t, 2*t) for t in (-1, 0, 1)] and 8-3 == 5
# the pitfall: with only nought and one, the line of (1, 1) is at a right angle to itself
assert (1*1+1*1) % 2 == 0
print('sums of 3.4: ok')
