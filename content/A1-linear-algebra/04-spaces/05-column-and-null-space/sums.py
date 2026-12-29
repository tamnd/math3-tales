"""The numbers of A1 4.5: four machines, what they build and what they lose. figs.py draws from them."""
from itertools import product

A = ((1, 0, 1), (0, 1, 1))      # the machine with three slots and two outlets
B = ((1, 2), (2, 4))            # the old machine
W = ((2, 1), (1, 2))            # the bricks of William, from 4.4
T = ((1, 0), (1, 1), (0, 1))    # two slots, three outlets
ABOVE, FRONT = ((1, 0, 0), (0, 1, 0)), ((1, 0, 0), (0, 0, 1))  # two cameras
SEEN = (3, 2)                   # what came out
LOST = (-1, -1, 1)              # what gives nothing
GOOD, BAD = (3, 6), (3, 5)      # two orders for the old machine


def mul(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def step(p, n, t):
    return tuple(a + t * b for a, b in zip(p, n, strict=True))


FAMILY = [step((3, 2, 0), LOST, t) for t in (-1, 0, 1, 2)]

if __name__ == '__main__':
    small = range(-6, 7)
    assert FAMILY == [(4, 3, -1), (3, 2, 0), (2, 1, 1), (1, 0, 2)]
    assert all(mul(A, v) == SEEN for v in FAMILY)
    assert mul(A, (1, 0, 0)) == (1, 0) and mul(A, (0, 1, 0)) == (0, 1) and mul(A, (0, 0, 1)) == (1, 1)
    assert mul(A, LOST) == (0, 0) and mul(A, (5, 5, -5)) == (0, 0)
    assert [v for v in product(small, repeat=3) if mul(A, v) == (0, 0)] == sorted((-t, -t, t) for t in small)
    assert all((mul(A, v) == SEEN) == (v == step((3, 2, 0), LOST, v[2])) for v in product(small, repeat=3))
    assert step((3, 2, 0), (2, 1, 1), -1) == (1, 1, -1) == tuple(-x for x in LOST)
    assert mul(A, (3, 6, 0)) == GOOD and mul(A, (3, 5, 0)) == BAD
    # the old machine
    assert all(mul(B, v) == ((v[0] + 2 * v[1]), 2 * (v[0] + 2 * v[1])) for v in product(small, repeat=2))
    assert mul(B, (3, 0)) == mul(B, (1, 1)) == mul(B, (5, -1)) == mul(B, (-1, 2)) == GOOD
    assert BAD[1] != 2 * BAD[0] and mul(B, (2, -1)) == (0, 0)
    # William loses nothing, and the tall machine neither
    assert W[0][0] * W[1][1] - W[0][1] * W[1][0] == 3
    assert [v for v in product(small, repeat=2) if mul(W, v) == (0, 0)] == [(0, 0)]
    assert [v for v in product(small, repeat=2) if mul(T, v) == (0, 0, 0)] == [(0, 0)]
    assert all(mul(T, v) == (v[0], v[0] + v[1], v[1]) for v in product(small, repeat=2))
    # the cat and the cock
    cat, cock = (3, 2, 0), (3, 2, 9)
    assert mul(ABOVE, cat) == mul(ABOVE, cock) and mul(FRONT, cat) == (3, 0) and mul(FRONT, cock) == (3, 9)
    assert [v for v in product(small, repeat=3) if mul(ABOVE + FRONT, v) == (0,) * 4] == [(0, 0, 0)]
    # think about it
    assert mul(A, (1, -3, 4)) == (5, 1) and mul(A, (5, 1, 0)) == (5, 1)
    C = ((1, 2), (0, 0))        # the second row of B minus twice the first
    assert C[1] == tuple(q - 2 * p for p, q in zip(*B, strict=True)) and mul(C, (2, -1)) == (0, 0) and mul(C, (1, 0)) == (1, 0) and mul(B, (1, 0)) == (1, 2)
    print('ok')
