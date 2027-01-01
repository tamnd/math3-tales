"""The numbers of A2 9.4: three things change places, one line and one plane are kept, and an egg has the numbers of a circle."""
from fractions import Fraction as F
from math import atan2, cos, degrees, isclose, pi, sin, sqrt

SHIFT = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]       # (a, b, c) becomes (c, a, b)
FLAT = [(2, -1, -1), (0, 1, -1)]                # two directions at right angles in the plane a + b + c = 0
ROUND, EGG = [[1, -1], [1, 1]], [[2, -2], [1, 0]]
SIXTH = [[F(2, 3), F(-1, 3), F(2, 3)], [F(2, 3), F(2, 3), F(-1, 3)], [F(-1, 3), F(2, 3), F(2, 3)]]


def flip(m):
    return [list(column) for column in zip(*m, strict=True)]


def times(a, b):
    return [[sum(x * y for x, y in zip(row, column, strict=True)) for column in zip(*b, strict=True)] for row in a]


def run(m, v):
    return tuple(sum(x * y for x, y in zip(row, v, strict=True)) for row in m)


def dot(u, v):
    return sum(x * y for x, y in zip(u, v, strict=True))


def unit(v):
    r = sqrt(dot(v, v))
    return tuple(x / r for x in v)


def seen_from(m, rods):
    """The plate of m for orthonormal rods."""
    return [[dot(r, run(m, s)) for s in rods] for r in rods]


def beats(v, count):
    rows = [tuple(v)]
    for _ in range(count):
        rows.append(run(SHIFT, rows[-1]))
    return rows


RODS = [unit((1, 1, 1)), *map(unit, FLAT)]
TIDY = seen_from(SHIFT, RODS)

if __name__ == '__main__':
    assert beats((5, 3, 1), 3) == [(5, 3, 1), (1, 5, 3), (3, 1, 5), (5, 3, 1)]
    assert beats((1, 1, 1), 1)[1] == (1, 1, 1)
    three = beats(FLAT[0], 3)
    assert three == [(2, -1, -1), (-1, 2, -1), (-1, -1, 2), (2, -1, -1)]
    assert all(dot(v, v) == 6 and sum(v) == 0 for v in three) and dot(three[0], three[1]) == dot(three[1], three[2]) == -3
    assert isclose(cos(2 * pi / 3), -3 / 6)
    assert times(flip(SHIFT), SHIFT) == times(SHIFT, flip(SHIFT)) == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    # only one real kept line: a kept push has c = l a, a = l b, b = l c, so l^3 = 1
    for l in (F(p, q) for q in range(1, 9) for p in range(-9, 10)):
        assert (l ** 3 == 1) == (l == 1)
    # the plate on the good rods
    want = [[1, 0, 0], [0, -.5, -sqrt(3) / 2], [0, sqrt(3) / 2, -.5]]
    assert all(isclose(TIDY[i][j], want[i][j], abs_tol=1e-12) for i in range(3) for j in range(3))
    # one complex line, two real rods: z = x + i y with y = sqrt(3) (0, 1, -1)
    x, y = FLAT[0], tuple(sqrt(3) * k for k in FLAT[1])
    z, number = [complex(p, q) for p, q in zip(x, y, strict=True)], complex(-.5, -sqrt(3) / 2)
    assert all(abs(a - number * b) < 1e-12 for a, b in zip(run(SHIFT, z), z, strict=True))
    assert all(abs(a - b) < 1e-12 for a, b in zip(z, (2, complex(-1, sqrt(3)), complex(-1, -sqrt(3))), strict=True))
    for got, p, q in ((run(SHIFT, x), -.5, sqrt(3) / 2), (run(SHIFT, y), -sqrt(3) / 2, -.5)):
        assert all(isclose(g, p * u + q * v, abs_tol=1e-12) for g, u, v in zip(got, x, y, strict=True))
    assert dot(x, x) == 6 and isclose(dot(y, y), 6) and dot(FLAT[0], FLAT[1]) == 0 and abs(sum(k * k for k in z)) < 1e-12
    assert abs(number ** 3 - 1) < 1e-12
    # a circle and an egg with the same numbers: l^2 - 2 l + 2 = 0 for 1 + i and 1 - i
    for m in (ROUND, EGG):
        assert m[0][0] + m[1][1] == 2 and m[0][0] * m[1][1] - m[0][1] * m[1][0] == 2
    assert abs((1 + 1j) ** 2 - 2 * (1 + 1j) + 2) == 0
    ring = [(cos(pi * k / 90), sin(pi * k / 90)) for k in range(180)]
    sizes = [sorted(dot(run(m, v), run(m, v)) for v in ring) for m in (ROUND, EGG)]
    assert isclose(sizes[0][0], 2) and isclose(sizes[0][-1], 2) and sizes[1][0] < .5 and sizes[1][-1] > 8.4
    assert [dot(run(EGG, v), run(EGG, v)) for v in ((1, 0), (0, 1), (1, 1), (-1, 1))] == [5, 4, 1, 17]
    assert (dot(run(flip(EGG), (1, 0)), run(flip(EGG), (1, 0)))) == 8
    assert run(EGG, (1, 1)) == (0, 1) and run(EGG, (-1, 1)) == (-4, -1) and dot((0, 1), (0, 1)) == 1 and dot((-4, -1), (-4, -1)) == 17
    # think about it: a sixth of a turn round (1, 1, 1); two beats of it are one beat of SHIFT
    assert run(SIXTH, (1, 1, 1)) == (1, 1, 1) and times(flip(SIXTH), SIXTH) == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    assert times(SIXTH, SIXTH) == SHIFT
    w = run(SIXTH, FLAT[0])
    assert w == (1, 1, -2) and F(dot(w, FLAT[0]), 6) == F(1, 2)
    assert isclose(degrees(atan2(sqrt(3) / 2, .5)), 60)
    print('ok')
