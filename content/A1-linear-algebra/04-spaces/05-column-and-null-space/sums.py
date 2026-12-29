"""Check the two boards of A1 4.5: which lights they make, and which turns make nothing."""
from itertools import product

A = ((1, 0, 1), (0, 1, 1))      # rows: left chain, right chain; columns: the three handles
B = ((1, 2), (2, 4))            # rows: chair of the clerk, chair of the mayor; columns: the two handles
N = range(-6, 7)


def mul(m, v): return tuple(sum(a * x for a, x in zip(r, v, strict=True)) for r in m)
def add(u, v): return tuple(a + b for a, b in zip(u, v, strict=True))
def sub(u, v): return tuple(a - b for a, b in zip(u, v, strict=True))


EVENING, MORNING = (3, 2, 0), (1, 0, 2)
assert mul(A, EVENING) == mul(A, MORNING) == (3, 2)
assert sub(MORNING, EVENING) == (-2, -2, 2) and mul(A, (-2, -2, 2)) == (0, 0)
quiet = [v for v in product(N, repeat=3) if mul(A, v) == (0, 0)]
assert quiet == [(-t, -t, t) for t in sorted(N, reverse=True)]
assert all(add(EVENING, q) in [v for v in product(range(-12, 13), repeat=3) if mul(A, v) == (3, 2)] for q in quiet)
# the other ways that Oliver writes down
assert all(mul(A, v) == (3, 2) for v in ((2, 1, 1), (0, -1, 3), (4, 3, -1)))
# the hot handle: two quiet steps back, and one handle alone flickers
assert add(MORNING, (2, 2, -2)) == EVENING and mul(A, add(MORNING, (0, 0, -1))) == (2, 1)
# board A makes every light
assert all(mul(A, (p, q, 0)) == (p, q) for p in N for q in N)

# board B: the mayor has always twice as much, (3, 3) cannot be made, only the dark is equal
lights = {mul(B, v) for v in product(range(-20, 21), repeat=2)}
assert all(q == 2*p for p, q in lights) and (3, 3) not in lights and [v for v in lights if v[0] == v[1]] == [(0, 0)]
assert mul(B, (2, -1)) == (0, 0) and mul(B, (1, 1)) == mul(B, (3, 0)) == mul(B, (-1, 2)) == mul(B, (5, -1)) == (3, 6)

# the shadow of a bead at height c over the place (a, b) falls on (a + c, b + c)
assert {mul(A, (3 - c, 2 - c, c)) for c in range(4)} == {(3, 2)}

# puzzles
assert mul(A, (1, -3, 4)) == (5, 1)
assert mul(B, (3, 0)) == (3, 6)
C = ((1, 2), (0, 0))            # board B after the wire is changed: mayor less two times clerk
assert C[1] == tuple(q - 2*p for p, q in zip(*B, strict=True)) and mul(C, (2, -1)) == (0, 0) and mul(C, (1, 1)) == (3, 0)
