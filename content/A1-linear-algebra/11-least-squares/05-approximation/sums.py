"""The numbers of A1 11.5: six spokes, the level line, the slow wave, the quick wave and two discs."""
from fractions import Fraction as F
from math import cos, isclose, pi, sin

ERRORS = [7, 2, -2, -1, -2, 2]
LEVEL, SLOW, QUICK = [1] * 6, [2, 1, -1, -2, -1, 1], [2, -1, -1, 2, -1, -1]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def weight(f, v):
    return F(dot(f, v), dot(v, v))


assert all(isclose(2 * cos(k * pi / 3), SLOW[k]) and isclose(2 * cos(2 * k * pi / 3), QUICK[k]) for k in range(6))
assert dot(SLOW, QUICK) == dot(SLOW, LEVEL) == dot(QUICK, LEVEL) == 0
assert [a * b for a, b in zip(SLOW, QUICK, strict=True)] == [4, -1, 1, -4, 1, -1]
assert (dot(ERRORS, SLOW), dot(SLOW, SLOW), dot(ERRORS, QUICK), dot(QUICK, QUICK), sum(ERRORS)) == (24, 12, 12, 12, 6)
assert [a * b for a, b in zip(ERRORS, SLOW, strict=True)] == [14, 2, 2, 2, 2, 2]
WEIGHTS = [weight(ERRORS, v) for v in (LEVEL, SLOW, QUICK)]
assert WEIGHTS == [1, 2, 1]
assert [1 + 2 * s + q for s, q in zip(SLOW, QUICK, strict=True)] == ERRORS
assert dot(ERRORS, ERRORS) == 66 == 6 + 48 + 12
FIRST = [e - 1 - 2 * s for e, s in zip(ERRORS, SLOW, strict=True)]            # the nail and the first disc
assert FIRST == QUICK and dot(FIRST, FIRST) == 12
assert all(weight([e - a - c * q for e, q in zip(ERRORS, QUICK, strict=True)], SLOW) == 2 for a in (-2, 0, 3) for c in (-1, 0, 5))


def wedge(row, k, up):
    """Press spoke k down to nought: the stiff rim lifts both neighbours."""
    return [0 if i == k else v + (up if (i - k) % 6 in (1, 5) else 0) for i, v in enumerate(row)]


W1 = wedge(ERRORS, 0, 3)
W2 = wedge(W1, 1, 2)
assert W1 == [0, 5, -2, -1, -2, 5] and W2 == [2, 0, 0, -1, -2, 5]

# puzzles
assert [1 + s + q for s, q in zip(SLOW, QUICK, strict=True)] == [5, 1, -1, 1, -1, 1]
f = [1, 2, 3, 2]
assert (weight(f, [1] * 4), weight(f, [1, 0, -1, 0]), weight(f, [0, 1, 0, -1])) == (2, -1, 0)
assert [2 * round(cos(5 * k * pi / 3), 9) for k in range(6)] == SLOW

# the signal that jumps, 32 times in a round
wave = [0 if k % 16 == 0 else 1 if k < 16 else -1 for k in range(32)]
b = {j: sum(v * sin(j * 2 * pi * k / 32) for k, v in enumerate(wave)) / 16 for j in (1, 3, 5, 7)}
left = [30 - 16 * sum(b[j] ** 2 for j in js) for js in ((1,), (1, 3), (1, 3, 5, 7))]
assert [round(v, 2) for v in left] == [4.23, 1.51, 0.27]
