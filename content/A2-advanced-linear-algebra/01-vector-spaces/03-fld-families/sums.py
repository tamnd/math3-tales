"""The numbers of A2 1.3: recipes, crossings, the river, the secret recipe and the puzzles."""
from itertools import product
from math import factorial, pi, sin


def value(p, x):
    return sum(c*x**k for k, c in enumerate(p))


def crossings(p, a=-10.0, b=10.0, n=40001):
    h = (b-a)/n
    return sum(value(p, a+h*(i+.37))*value(p, a+h*(i+1.37)) < 0 for i in range(n-1))


# The recipe 3, -1, 0, 0, 2 and its line.
assert [value([3, -1, 0, 0, 2], x) for x in (-1, 0, 1)] == [6, 3, 4]

# One of each up to 3,012: quiet in the middle, high at one and minus one and beyond.
one = lambda x: (x**3013-1)/(x-1)  # noqa: E731
assert abs(one(.5)-2) < 1e-9 and .5 < one(-.9) < .6 and one(1.01) > 1e14 and one(-1.01) > 1e12 and 3012 % 2 == 0
assert 3012*.65 < 2000 and 5*3012/3600 < 5  # two kilometres there; a jar in five seconds is a morning and a bit

# No recipe crosses the middle line more often than its last jar says: all with small numbers.
for n in (1, 2, 3):
    assert max(crossings(p, -4, 4, 401) for p in product(range(-2, 3), repeat=n+1) if p[-1]) == n
for p, k in (([-1, 1], 1), ([-2, 0, 1], 2), ([1, -3, 0, 1], 3), ([4, 0, -5, 0, 1], 4)): assert crossings(p) == k
assert 212-1 == 211  # the jars 1 to x^211 are two hundred and twelve

# The river: the card with nine jars, the last one x^17, is right to about a hundredth up to the second crossing.
card = [0 if k % 2 == 0 else (-1)**(k//2)/factorial(k) for k in range(18)]
assert sum(c != 0 for c in card) == 9 and card[3] == -1/6 and card[5] == 1/120
assert max(abs(value(card, 2*pi*i/500)-sin(2*pi*i/500)) for i in range(501)) < .013 and value(card, 11) > 50

# Two questions for a secret recipe.
assert value([2, 0, 5, 1], 1) == 8 and value([2, 0, 5, 1], 10) == 1502
for p in product(range(4), repeat=4):
    s = value(p, 1); b = 10 if s < 10 else 100; v = value(p, b)
    assert s < b and [v//b**k % b for k in range(4)] == list(p)

# Puzzle 1: the mixed jars 1, 1+x, 1+x+x^2, ...
mixed = [[1]*(k+1)+[0]*(4-k) for k in range(5)]
combine = lambda c: [sum(a*m[k] for a, m in zip(c, mixed, strict=True)) for k in range(5)]  # noqa: E731
assert combine([0, -1, 1, 0, 0]) == [0, 0, 1, 0, 0] and combine([4, -1, 0, -2, 2]) == [3, -1, 0, 0, 2]

# The play: each order that can be filled needs at most six spoons of a jar; the fourth one crosses four times and has jars up to x^3.
for p, jars in (([2, -1], 4), ([-2, 0, 1], 4), ([1, -3, 0, 1], 4), ([4, 0, -5, 0, 1], 5)): assert len(p) <= jars and max(map(abs, p)) <= 6
assert [crossings(p, -2.5, 2.5, 5001) for p in ([2, -1], [-2, 0, 1], [1, -3, 0, 1], [4, 0, -5, 0, 1])] == [1, 2, 3, 4]

# One without end that has a sum: 1 + 1/2 + 1/4 + ... comes near to 2.
assert abs(sum(.5**k for k in range(60))-2) < 1e-12
