"""Check the clubs of A1 4.3 on pictures of nine lamps, and the puzzles."""
from itertools import product
from random import Random

DARK = (0,) * 9


def add(u, v): return tuple(a + b for a, b in zip(u, v, strict=True))
def mul(c, u): return tuple(c * a for a in u)
def rows(p): return [p[i:i+3] for i in (0, 3, 6)]
def mirror(p): return all(r[0] == r[2] for r in rows(p))
def across(p): return all(len(set(r)) == 1 for r in rows(p))
def down(p): return len(set(rows(p))) == 1
def stripes(p): return across(p) or down(p)
def cheer(p): return min(p) >= 0
def decree(p): return p[4] == 10
def rescued(p): return p[4] == 2 * p[5]


# the pictures of the tale
A, B = (6, 0, 6, 6, 0, 6, 0, 6, 0), (0, 3, 0, 0, 9, 0, 0, 3, 0)
R, C = (5, 5, 5, 0, 0, 0, 5, 5, 5), (5, 0, 5, 5, 0, 5, 5, 0, 5)
assert mirror(A) and mirror(B) and add(A, B) == (6, 3, 6, 6, 9, 6, 0, 9, 0) and mirror(add(A, B)) and mirror(mul(-1, A))
assert stripes(R) and stripes(C) and add(R, C) == (10, 5, 10, 5, 0, 5, 10, 5, 10) and not stripes(add(R, C))
assert cheer(A) and not cheer(mul(-1, A)) and cheer(add(A, B))
assert not decree(DARK) and 10 + 10 == 20
assert all(f(DARK) for f in (mirror, stripes, cheer, rescued))

# the rescued decree survives everything on the paper
rng = Random(4)
for _ in range(300):
    u, v = ([rng.randint(-9, 9) for _ in range(9)] for _ in range(2))
    u[4], v[4] = 2 * u[5], 2 * v[5]
    assert rescued(add(u, v)) and rescued(mul(rng.randint(-5, 5), u))

# puzzle 1: a x + b x^2 stays, 1 + a x + b x^2 does not, with the numbers in front of 1, x, x^2
assert add((0, 1, 2), (0, 3, -2)) == (0, 4, 0) and add((1, 1, 2), (1, 3, -2)) == (2, 4, 0)

# puzzle 2: x + y + z = 0
P = [p for p in product(range(-3, 4), repeat=3) if sum(p) == 0]
assert all(sum(add(p, q)) == 0 for p in P for q in P) and (1, -1, 0) in P and (0, 1, -1) in P

# the square of Duerer and the sum of two squares of the same kind
D = ((16, 3, 2, 13), (5, 10, 11, 8), (9, 6, 7, 12), (4, 15, 14, 1))


def lines(m): return [sum(r) for r in m] + [sum(c) for c in zip(*m, strict=True)] + [sum(m[i][i] for i in range(4)), sum(m[i][3-i] for i in range(4))]


assert set(lines(D)) == {34} and D[3][1:3] == (15, 14)
T = tuple(zip(*D, strict=True))
assert set(lines([[a + b for a, b in zip(r, s, strict=True)] for r, s in zip(D, T, strict=True)])) == {68}
