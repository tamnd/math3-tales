"""The numbers of A2 9.1: the plate 1 1 over -1 3, its one kept line, and its set-up at right angles."""
from fractions import Fraction as F

PLATE = [[1, 1], [-1, 3]]
PUSHES = [(1, 0), (0, 1), (2, 1), (1, 2), (1, -1), (1, 1)]
STEEP = (99, 100)                               # the second rod of Oliver
RODS = {'plain': ((1, 0), (0, 1)), 'near': ((F(3, 5), F(4, 5)), (F(-4, 5), F(3, 5)))}  # rods of the length 1
QUARTER = [[0, -1], [1, 0]]


def run(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def seen_from(m, first, second):
    """The plate of m for two rods at a right angle. The rods need not have the length 1, but they must have equal lengths."""
    size = F(dot(first, first))
    answers = [run(m, first), run(m, second)]
    return [[dot(rod, a) / size for a in answers] for rod in (first, second)]


def squares(m):
    return sum(x * x for row in m for x in row)


def turned(m, v):
    """The cross number of v and its answer. It is negative if the answer lies to the right of v, and 0 if the line is kept."""
    a = run(m, v)
    return v[0] * a[1] - v[1] * a[0]


SCHUR = seen_from(PLATE, (1, 1), (-1, 1))
NEAR = seen_from(PLATE, *RODS['near'])

# complex numbers as pairs (real, imaginary)
I, MINUS_I, ONE, ZERO = (0, 1), (0, -1), (1, 0), (0, 0)


def add(z, w):
    return z[0] + w[0], z[1] + w[1]


def mul(z, w):
    return z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0]


def conj(z):
    return z[0], -z[1]


def ruler(u, v):
    """The inner product of Chapter 8: the first list is conjugated."""
    total = ZERO
    for z, w in zip(u, v, strict=True):
        total = add(total, mul(conj(z), w))
    return total


def run_complex(m, v):
    return tuple(add(mul((row[0], 0), v[0]), mul((row[1], 0), v[1])) for row in m)


if __name__ == '__main__':
    assert [run(PLATE, v) for v in PUSHES] == [(1, -1), (1, 3), (3, 1), (3, 5), (0, -4), (2, 2)]
    # only one line is kept: the cross number is -(x - y)^2
    for x in range(-12, 13):
        for y in range(-12, 13):
            assert turned(PLATE, (x, y)) == -(x - y) ** 2
    # the characteristic polynomial l^2 - 4 l + 4 = (l - 2)^2
    trace, det = PLATE[0][0] + PLATE[1][1], PLATE[0][0] * PLATE[1][1] - PLATE[0][1] * PLATE[1][0]
    assert (trace, det) == (4, 4)
    # the second rod of Oliver
    assert run(PLATE, STEEP) == (199, 201)
    assert (-99 * 1 + 99, -99 * 1 + 100) == (0, 1)
    # the set-up of the turner
    assert dot((1, 1), (-1, 1)) == 0
    assert run(PLATE, (-1, 1)) == (0, 4) == (2 * 1 + 2 * -1, 2 * 1 + 2 * 1)
    assert SCHUR == [[2, 2], [0, 2]]
    # the way round for the push (0, 1)
    half = (F(1, 2), F(1, 2))
    assert (half[0] - half[1], half[0] + half[1]) == (0, 1)
    assert run(SCHUR, half) == (2, 1)
    assert (2 * 1 + 1 * -1, 2 * 1 + 1 * 1) == (1, 3) == run(PLATE, (0, 1))
    # the squares
    for rod in RODS['near']:
        assert dot(rod, rod) == 1
    assert dot(*RODS['near']) == 0
    assert NEAR == [[F(228, 100), F(196, 100)], [F(-4, 100), F(172, 100)]]
    assert squares(PLATE) == squares(SCHUR) == squares(NEAR) == 12
    assert [round(float(x * x), 2) for row in NEAR for x in row] == [5.2, 3.84, 0.0, 2.96]
    # the quarter turn: no real line, two complex ones at a right angle
    assert all(turned(QUARTER, (x, y)) == x * x + y * y for x in range(-5, 6) for y in range(-5, 6))
    u, w = (ONE, MINUS_I), (ONE, I)
    assert run_complex(QUARTER, u) == (I, ONE) == tuple(mul(I, z) for z in u)
    assert run_complex(QUARTER, w) == (MINUS_I, ONE) == tuple(mul(MINUS_I, z) for z in w)
    assert ruler(u, w) == ZERO and ruler(u, u) == ruler(w, w) == (2, 0)
    # think about it: 0 0 over 1 0 with the two rods in the other order
    assert seen_from([[0, 0], [1, 0]], (0, 1), (1, 0)) == [[0, 1], [0, 0]]
    # question 2: a third number on the diagonal of a real 3 by 3 plate; question 3: 2 1 over 1 2 on the rods (1,1), (-1,1)
    assert seen_from([[2, 1], [1, 2]], (1, 1), (-1, 1)) == [[3, 0], [0, 1]]
    print('ok')
