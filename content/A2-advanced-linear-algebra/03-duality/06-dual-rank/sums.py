"""Check the numbers of tale 3.6: the small machine, what it forgets, the labels that come to the front, the heaps and the puzzles."""
from fractions import Fraction as F
from itertools import combinations, permutations, product

SMALL = [(1, 2, 1), (2, 4, 2), (1, 1, 0)]
say = lambda g, v: sum(a*b for a, b in zip(g, v, strict=True))
run = lambda m, v: [say(r, v) for r in m]
back = lambda g, m: tuple(sum(g[i]*m[i][j] for i in range(len(m))) for j in range(len(m[0])))
turn = lambda m: [tuple(c) for c in zip(*m, strict=True)]


def rank(m):
    m = [[F(x) for x in r] for r in m]; k = 0
    for j in range(len(m[0]) if m else 0):
        p = next((i for i in range(k, len(m)) if m[i][j]), None)
        if p is None:
            continue
        m[k], m[p] = m[p], m[k]
        for i in range(k+1, len(m)):
            q = m[i][j]/m[k][j]; m[i] = [a-q*b for a, b in zip(m[i], m[k], strict=True)]
        k += 1
    return k


def heap(strips):
    """The right heap of Isolka: a strip goes there if it says something new."""
    right = []
    for s in strips:
        if rank([*right, s]) > len(right):
            right.append(s)
    return right


BOX = list(product(range(-3, 4), repeat=3))
# the small machine forgets one direction, and keeps two
gone = [v for v in BOX if run(SMALL, v) == [0, 0, 0]]
assert gone == [(t, -t, t) for t in range(-3, 4)] and run(SMALL, (1, -1, 1)) == [0, 0, 0]
assert rank(SMALL) == rank(turn(SMALL)) == 2 == 3-1
assert run(SMALL, (3, 1, 2)) == [7, 14, 4] == run(SMALL, (4, 0, 3))
# a label comes to the front exactly when it shows nought on the forgotten setting
for g in BOX:
    assert (rank([*SMALL, g]) == 2) == (say(g, (1, -1, 1)) == 0)
# the strips of the play
for g, w in (((0, 1, 1), (1, 0, -1)), ((2, 3, 1), (1, 0, 1)), ((1, 0, -1), (-1, 0, 2))):
    assert back(w, SMALL) == g and say(g, (1, -1, 1)) == 0
assert say((1, 0, 0), (1, -1, 1)) == 1 and say((1, 1, 1), (1, -1, 1)) == 1
# only the first two pots: two directions are forgotten, one strip is new
TWO = SMALL[:2]
assert rank(TWO) == rank(turn(TWO)) == 1 and all(run(TWO, v) == [0, 0] for v in ((1, 0, -1), (2, -1, 0))) and rank([(1, 0, -1), (2, -1, 0)]) == 2
# the numbers of the story
assert 8-2 == 6 and 8-7 == 1 and 2+3+8 == 13 and 400-1-13 == 386
# puzzle 1: four pots, six dials, three directions forgotten
assert 6-3 == 3 and 4-3 == 1
# puzzle 2
P = [(1, 0, 1), (0, 1, 1)]
assert run(P, (1, 1, -1)) == [0, 0] and rank(P) == 2
assert [say(g, (1, 1, -1)) for g in ((1, -1, 0), (1, 1, 1), (2, 3, 5))] == [0, 1, 0]
assert back((1, -1), P) == (1, -1, 0) and back((2, 3), P) == (2, 3, 5)
# puzzle 3: the right heap has two strips in each order, and never the first two together
heaps = {frozenset(heap(p)) for p in permutations(SMALL)}
assert heaps == {frozenset(c) for c in combinations(SMALL, 2) if set(c) != set(TWO)}
print('sums of 3.6: ok')
