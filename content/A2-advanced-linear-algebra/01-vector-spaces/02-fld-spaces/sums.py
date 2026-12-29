"""The numbers of A2 1.2: strange ways to add, and the board with twelve lines."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import isclose, sqrt

# The gears: adding is multiplying, stretching is a power. All laws hold, tried on many numbers.
G, C = [.5, 1/3, 1, 2, 3, 5, 6], [-2, -1, 0, .5, 1, 2, 3]
add, mul = (lambda g, h: g*h), (lambda c, g: g**c)
assert add(2, 2) == 4 and add(2, 3) == 6 and add(2, Q(1, 2)) == 1 and add(3, Q(1, 3)) == 1 and mul(3, 2) == 8
for g, h, k in product(G, repeat=3):
    assert add(g, h) == add(h, g) and isclose(add(add(g, h), k), add(g, add(h, k))) and add(g, 1) == g and isclose(add(g, 1/g), 1)
for g, h, a, b in product(G, G, C, C):
    assert isclose(mul(a, mul(b, g)), mul(a*b, g)) and mul(1, g) == g
    assert isclose(mul(a, add(g, h)), add(mul(a, g), mul(a, h))) and isclose(mul(a+b, g), add(mul(a, g), mul(b, g)))
assert Q(3, 2)**2 == Q(9, 4) > 2 and isclose(add(sqrt(2), sqrt(2)), 2)

# Two sieves let through what the finer one lets through. Only the widest changes nothing, and no other one has an opposite.
S = [1, 2, 3, 4, 6]
assert all(min(s, 6) == s for s in S) and [s for s in S if any(min(s, t) == 6 for t in S)] == [6]

# The polite machine makes nought of everything, here on the clock with five hours. Nine laws hold and one falls.
F, nil = range(5), lambda c, v: 0
for a, b, u, v in product(F, repeat=4):
    assert nil(a, nil(b, u)) == nil(a*b % 5, u) and nil(a, (u+v) % 5) == (nil(a, u)+nil(a, v)) % 5 and nil((a+b) % 5, u) == (nil(a, u)+nil(b, u)) % 5
assert nil(1, 2) != 2

# A panel with three switches: three times is once.
for p in product((0, 1), repeat=3):
    assert tuple(3*x % 2 for x in p) == p
assert 2**3 == 8

# The board: nine squares, twelve lines, four of them broken; four through each square; at most four crosses without a line.
P = list(product(range(3), repeat=2))
LINES = {frozenset(((x+t*u) % 3, (y+t*v) % 3) for t in range(3)) for x, y in P for u, v in P if (u, v) != (0, 0)}
OLD = [{(x, y) for x in range(3)} for y in range(3)]+[{(x, y) for y in range(3)} for x in range(3)]+[{(x, x) for x in range(3)}, {(x, 2-x) for x in range(3)}]
assert len(LINES) == 12 and all(frozenset(o) in LINES for o in OLD) and len(LINES)-len(OLD) == 4
assert all(sum(p in m for m in LINES) == 4 for p in P)
free = [k for k in range(10) if any(not any(m <= set(c) for m in LINES) for c in combinations(P, k))]
assert max(free) == 4 and (9+1)//2 == 5

# The puzzles: 3 twice is 9, minus one times 5 is a fifth; labels that are 3 too large; the boards.
assert mul(2, 3) == 9 and Q(5)**-1 == Q(1, 5)
shift = lambda a, b: a+b-3  # noqa: E731
assert shift(5, 6) == 8 and all(shift(3, a) == a for a in range(-9, 10)) and shift(5, 1) == 3
assert 3**9 == 19683

# The play: the five boxes, their nothing, the marked one and its opposite.
W = [Q(1, 3), Q(1, 2), 1, 2, 3, 6]
BOXES = [(range(5), lambda a, b: (a+b) % 5, 0, 2, 3), (W, lambda a, b: a*b, 1, 3, Q(1, 3)), (range(-1, 8), shift, 3, 5, 1),
         (S, min, 6, 2, None), (list(product((0, 1), repeat=2)), lambda a, b: tuple((x+y) % 2 for x, y in zip(a, b, strict=False)), (0, 0), (1, 0), (1, 0))]
for things, plus, nothing, marked, opposite in BOXES:
    assert [n for n in things if all(plus(n, t) == t for t in things)] == [nothing]
    assert [t for t in things if plus(marked, t) == nothing] == ([] if opposite is None else [opposite])

# The cards: 81 cards in the game, and good messages of the code with seven places add up to good messages.
assert 3**4 == 81
code = [w for w in product((0, 1), repeat=7) if all(sum(w[i-1] for i in range(1, 8) if i >> b & 1) % 2 == 0 for b in range(3))]
assert len(code) == 16 and all(tuple((x+y) % 2 for x, y in zip(u, v, strict=False)) in code for u in code for v in code)
