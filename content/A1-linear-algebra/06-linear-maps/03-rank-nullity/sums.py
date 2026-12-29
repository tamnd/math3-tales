"""Check the numbers of A1 6.3: the machine with three slots, the two boxes, the shadow on the wall, the play and the puzzles."""
from fractions import Fraction as F
from itertools import combinations


def rank(rows):
    m, r = [[F(v) for v in row] for row in rows], 0
    for c in range(len(m[0]) if m else 0):
        p = next((i for i in range(r, len(m)) if m[i][c]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        m[r] = [v/m[r][c] for v in m[r]]
        m = [row if i == r else [a-row[c]*b for a, b in zip(row, m[r], strict=True)] for i, row in enumerate(m)]
        r += 1
    return r


T = lambda x, y, z: (x+y, z)
assert T(2, 3, 7) == T(4, 1, 7) == (5, 7)
assert all(T(a, 0, b) == (a, b) for a in range(-9, 10) for b in range(-9, 10))
one = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
two = [(1, -1, 0), (1, 0, 0), (0, 0, 1)]
assert rank(one) == rank(two) == 3
assert [T(*k) for k in one] == [(1, 0), (1, 0), (0, 1)] and [T(*k) for k in two] == [(0, 0), (1, 0), (0, 1)]
# in the first box nobody is forgotten, but only two of the three things that come out are needed
assert all(any(T(*k)) for k in one) and rank([T(*k) for k in one]) == 2
# Alice's walk through the second box: (2, 3, 7) = -3(1, -1, 0) + 5(1, 0, 0) + 7(0, 0, 1)
assert tuple(-3*a+5*b+7*c for a, b, c in zip(*two, strict=True)) == (2, 3, 7)

# the shadow on the wall is not on one line through its feet, so two numbers come out
feet, head, hand = (2, 1), (5, 4), (6, 4)
h, a = (head[0]-feet[0], head[1]-feet[1]), (hand[0]-feet[0], hand[1]-feet[1])
assert h == (3, 3) and a == (4, 3) and h[0]*a[1]-h[1]*a[0] == -3

# the page of the book: in, out, forgotten
page = [
    ('window', [(1, 0), (0, 0)], 2, 1, 1), ('balance', [(1, 1)], 2, 1, 1), ('leaning gate', [(1, 1), (0, 1)], 2, 2, 0),
    ('three slots', [(1, 1, 0), (0, 0, 1)], 3, 2, 1), ('bricked up', [(0, 0), (0, 0)], 2, 0, 2),
]
for _, m, n, r, k in page:
    assert len(m[0]) == n and rank(m) == r and n == r+k

# the play: each gate has a true box in the rack, and there is a false one that looks good
rack = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, -1, 0), (0, 1, -1), (1, 1, 1), (1, 1, 0), (2, -1, -1)]
gates = [(lambda x, y, z: (x+y, z), 2), (lambda x, y, z: (x-y, y-z), 2), (lambda x, y, z: (x+y+z, 0), 1)]
for g, r in gates:
    true = false = 0
    for box in combinations(rack, 3):
        if rank(box) < 3:
            continue
        out = [g(*k) for k in box if any(g(*k))]
        assert rank([g(*k) for k in box]) == r
        if len(out) == rank(out) if out else True:
            assert 3-len(out) == 3-r
            true += 1
        else:
            false += 1
    assert true and false, (true, false)

# puzzles
assert 100-30 == 70 and 5-3 == 2
S = [(1, 2), (2, 4)]
assert rank(S) == 1 and 2-1 == 1
print('6.3 ok')
