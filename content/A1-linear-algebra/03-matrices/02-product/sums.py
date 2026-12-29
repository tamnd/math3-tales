"""Every number of A1 3.2 that a reader can check. mul(A, B) is the plate of: first B, then A."""
from itertools import product


def go(m, p):
    return m[0]*p[0]+m[1]*p[1], m[2]*p[0]+m[3]*p[1]


def mul(a, b):
    """Send the two arrows of b through a, and write where they land downwards."""
    p, q = go(a, (b[0], b[2])), go(a, (b[1], b[3]))
    return p[0], q[0], p[1], q[1]


S, Q, M, L, W = (2, 0, 0, 1), (0, -1, 1, 0), (0, 1, 1, 0), (1, 1, 0, 1), (2, 1, 1, 3)

# the bridge: stretch and turn, turn and stretch
assert go(S, (0, 4)) == (0, 4) and go(Q, (0, 4)) == (-4, 0) and go(S, (-4, 0)) == (-8, 0)
assert mul(Q, S) == (0, -1, 2, 0) and mul(S, Q) == (0, -2, 1, 0)
assert go(mul(S, Q), (0, 4)) == (-8, 0) and go(mul(Q, S), (0, 4)) == (-4, 0)
assert go(Q, (1, 0)) == (0, 1) and go(S, (0, 1)) == (0, 1) and go(Q, (0, 1)) == (-1, 0) and go(S, (-1, 0)) == (-2, 0)

# no two of the stretcher, the turner and the mirror change places
assert all(mul(a, b) != mul(b, a) for a, b in ((S, Q), (S, M), (Q, M)))

# the leaner first and the machine at the window second, then the other way
assert mul(W, L) == (2, 3, 1, 4) and mul(L, W) == (3, 4, 1, 3)
assert go(L, (0, 1)) == (1, 1) and go(W, (1, 1)) == (3, 4) and 1*1+3*1 == 4

# row times column is the same as following the two arrows, and the grouping does not matter
R = range(-1, 2)
for a in product(R, repeat=4):
    for b in product(R, repeat=4):
        assert mul(a, b) == (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3], a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3])
        assert mul(mul(a, b), W) == mul(a, mul(b, W))
    assert mul(a, (1, 0, 0, 1)) == a == mul((1, 0, 0, 1), a)

# the book: x to the right, y away from you, z up. Stand it up, and turn it a quarter to the left
stand = lambda p: (p[0], -p[2], p[1])  # noqa: E731
turn = lambda p: (-p[1], p[0], p[2])  # noqa: E731
front, top = (0, 0, 1), (0, 1, 0)
assert (turn(stand(front)), turn(stand(top))) == ((1, 0, 0), (0, 0, 1))   # the cover looks to the right, the title is upright
assert (stand(turn(front)), stand(turn(top))) == ((0, -1, 0), (-1, 0, 0))  # the cover looks at you, the title lies on its side

# puzzles
assert go(M, go(S, (1, 3))) == (3, 2) and go(S, go(M, (1, 3))) == (6, 1) and mul(M, S) == (0, 1, 2, 0) and mul(S, M) == (0, 2, 1, 0)
A, B = (1, 2, 0, 1), (3, 0, 1, 2)
assert mul(A, B) == (5, 4, 1, 2) and go(B, (1, 1)) == (3, 3) and go(A, (3, 3)) == (9, 3) == go(mul(A, B), (1, 1))
T, E = (1, 0, 0, 3), (2, 0, 0, 2)
D = dict(S=S, T=T, Q=Q, E=E)
pairs = {(m, n) for m in D for n in D if m < n and mul(D[m], D[n]) == mul(D[n], D[m])}
assert pairs == {('S', 'T'), ('E', 'S'), ('E', 'T'), ('E', 'Q')}

# the play: at most four machines on the belt; the shortest belts for each job
belts = {}
for n in range(1, 5):
    for b in product('SQM', repeat=n):
        m = (1, 0, 0, 1)
        for k in b:
            m = mul({'S': S, 'Q': Q, 'M': M}[k], m)
        belts.setdefault(m, []).append(''.join(b))
assert belts[(0, -2, 1, 0)][0] == 'QS' and belts[(1, 0, 0, 2)][0] == 'MSM'
assert sorted(b for b in belts[(-2, 0, 0, -1)] if len(b) == 3) == ['QQS', 'SQQ']
assert all(abs(m[0]*m[3]-m[1]*m[2]) in (1, 2, 4, 8, 16) for m in belts)  # nothing gets smaller, so half a bridge cannot be made
print('3.2 ok')
