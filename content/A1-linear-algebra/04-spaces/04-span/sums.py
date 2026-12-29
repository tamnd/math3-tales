"""Check the bricks and the curves of A1 4.4, and the counts on the card."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

X = range(-2, 3)


def at(p, x): return sum(c * x**k for k, c in enumerate(p))
def heights(p): return [at(p, x) for x in X]
def mix(cs, ps): return tuple(sum(c * p[k] for c, p in zip(cs, ps, strict=True)) for k in range(3))
def steps(h): return [b - a for a, b in zip(h, h[1:], strict=False)]


# the two bricks of William: a floor, and the third brick adds nothing
U, V = (2, 1), (1, 2)
def lay(a, b): return (a*U[0] + b*V[0], a*U[1] + b*V[1])
assert lay(1, 2) == (4, 5) and lay(F(1, 3), F(1, 3)) == (1, 1) and lay(2, -1) == (3, 0)
rng = Random(4)
for _ in range(200):
    p, q = rng.randint(-20, 20), rng.randint(-20, 20)
    assert lay(F(2*p - q, 3), F(2*q - p, 3)) == (p, q)

# the garland: arch, arch that has walked to the right, bowl
OLI, ALI = ((1, 0, 0), (0, 1, 0), (0, 0, 1)), ((1, 0, 0), (1, 1, 0), (1, 1, 1))
ARCH, RIGHT = (4, 0, -1), (3, 2, -1)
assert heights(ARCH) == [0, 3, 4, 3, 0] and heights(RIGHT) == [-5, 0, 3, 4, 3]
assert all(at(RIGHT, x) == 4 - (x - 1)**2 for x in X)
assert all(at((4 - t*t, 2*t, -1), x) == 4 - (x - t)**2 for x in X for t in range(-3, 4))
assert mix((1, 3, -1), ALI) == RIGHT and mix((3, 2, -1), OLI) == RIGHT
assert mix((5, -7, 5), ALI) == (3, -2, 5)
assert mix((-1, 1, 0), ALI) == (0, 1, 0) and mix((0, -1, 1), ALI) == (0, 0, 1)
for _ in range(200):
    a, b, c = (rng.randint(-9, 9) for _ in range(3))
    assert mix((a - b, b - c, c), ALI) == (a, b, c)

# the wave: three times on the same height, so no three handles can make it
WAVE = (0, -4, 0, 1)
W = heights(WAVE)
assert W == [0, 3, 0, -3, 0]
assert steps(steps(heights(ARCH))) == [-2, -2, -2] and steps(steps(W)) == [-6, 0, 6] and steps(steps(heights(RIGHT))) == [-2, -2, -2]
for _ in range(300):
    p = [rng.randint(-9, 9) for _ in range(3)]
    assert len(set(steps(steps(heights(p))))) == 1 and steps(steps(heights(p)))[0] == 2 * p[2]

# five lamps and five handles make everything: the wheels 1, x, ..., x^4 at five places
det = 1
for a, b in combinations(X, 2): det *= b - a
assert det != 0

# puzzles
assert steps(steps([1, 2, 5, 10, 17])) == [2, 2, 2] and heights((5, 4, 1)) == [1, 2, 5, 10, 17]
assert mix((1, 1, 0), ((1, 0, 1), (1, 0, -1), (0, 0, 0))) == (2, 0, 0)
