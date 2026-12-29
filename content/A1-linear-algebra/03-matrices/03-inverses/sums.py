"""Every number of A1 3.3 that a reader can check. mul(A, B) is the plate of: first B, then A."""
from fractions import Fraction as F
from itertools import product


def go(m, p):
    return m[0]*p[0]+m[1]*p[1], m[2]*p[0]+m[3]*p[1]


def mul(a, b):
    p, q = go(a, (b[0], b[2])), go(a, (b[1], b[3]))
    return p[0], q[0], p[1], q[1]


def back(m):
    """The plate of the machine that undoes m."""
    a, b, c, d = m
    n = F(a*d-b*c)
    return d/n, -b/n, -c/n, a/n


ONE = (1, 0, 0, 1)
S, Q, P, W, L, M = (2, 0, 0, 1), (0, -1, 1, 0), (1, 0, 0, 0), (2, 1, 1, 3), (1, 1, 0, 1), (0, 1, 1, 0)
half, unturn = (F(1, 2), 0, 0, 1), (0, 1, -1, 0)
assert back(S) == half and back(Q) == unturn

# up again in the wrong order and in the right one
assert go(unturn, (-8, 0)) == (0, 8) and go(half, (0, 8)) == (0, 8)
assert go(half, (-8, 0)) == (-4, 0) and go(unturn, (-4, 0)) == (0, 4)
assert mul(unturn, half) == (0, 1, -F(1, 2), 0) == back(mul(S, Q)) and go(back(mul(S, Q)), (-8, 0)) == (0, 4)

# the press: two arrows, one place
assert go(P, (3, 2)) == go(P, (3, 100)) == (3, 0)
# after the press everything lies on one line, whatever four numbers the box has
R = range(-3, 4)
for m in product(R, repeat=4):
    a, b, c = (go(m, go(P, p)) for p in ((3, 2), (3, 100), (6, 1)))
    assert a == b and c == (2*a[0], 2*a[1])

# the machine at the window
assert back(W) == (F(3, 5), -F(1, 5), -F(1, 5), F(2, 5)) and go(back(W), (10, 10)) == (4, 2)
assert mul(back(W), W) == ONE == mul(W, back(W))
# if one side gives the machine that does nothing, the other side does too
for a in product(R, repeat=4):
    if a[0]*a[3]-a[1]*a[2]: assert mul(back(a), a) == ONE == mul(a, back(a))

# the letter: A is 1, B is 2, ..., Z is 26
KEY, OPEN = (2, 1, 1, 1), (1, -1, -1, 2)
num = [ord(c)-64 for c in 'MEOW']
assert num == [13, 5, 15, 23] and back(KEY) == OPEN
assert go(KEY, num[:2]) == (31, 18) and go(KEY, num[2:]) == (53, 38) and go(OPEN, (31, 18)) == (13, 5) and go(OPEN, (53, 38)) == (15, 23)
BAD = (1, 2, 2, 4)
assert go(BAD, (5, 1)) == go(BAD, (3, 2)) == (7, 14)

# puzzles
assert back(L) == (1, -1, 0, 1) and back(M) == M
assert go((2, 4, 1, 2), (2, 0)) == go((2, 4, 1, 2), (0, 1)) == (4, 2) and 2*2-4*1 == 0 and 2*2-3*1 == 1 and back((2, 3, 1, 2)) == (2, -3, -1, 2)
w = [go(OPEN, p) for p in ((31, 26), (18, 15), (22, 13))]
assert ''.join(chr(64+int(k)) for p in w for k in p) == 'EUCLID'

# the play: every job but the press has a machine that brings the house back, with halves on the knobs
steps = [F(k, 2) for k in range(-4, 5)]
for m in (Q, S, mul(S, Q), L): assert all(k in steps for k in back(m))
assert not any(mul(m, P) == ONE for m in product(steps, repeat=4))
print('3.3 ok')
