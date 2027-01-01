"""The numbers of A2 9.3: a machine that turns quietly, one that wobbles, and why a corner must be 0."""
from fractions import Fraction as F

QUIET = [[2, 1j], [1j, 2]]
WOBBLE = [[1, 1], [0, 2]]
PLATE = [[2, 1], [1, 2]]
AXES = ((1, 1), (1, -1))
SKEW = ((1, 0), (1, 1))                         # the two kept lines of WOBBLE


def flip(m):
    return [[x.conjugate() for x in column] for column in zip(*m, strict=True)]


def times(a, b):
    return [[sum(x * y for x, y in zip(row, column, strict=True)) for column in zip(*b, strict=True)] for row in a]


def run(m, v):
    return tuple(sum(x * y for x, y in zip(row, v, strict=True)) for row in m)


def dot(u, v):
    return sum(x.conjugate() * y for x, y in zip(u, v, strict=True))


def size(v):
    return dot(v, v).real


def normal(m):
    return times(flip(m), m) == times(m, flip(m))


def pieces(v, axes):
    """The two pieces of v along two directions of the real plane."""
    (a, b), (c, d) = axes
    det = a * d - b * c
    s, t = F(v[0] * d - v[1] * c, det), F(a * v[1] - b * v[0], det)
    return (s * a, s * b), (t * c, t * d)


def reading(m, v):
    """The average push: the number <v, m v> after division by the squared length of v."""
    return F(dot(v, run(m, v)), dot(v, v))


if __name__ == '__main__':
    assert run(QUIET, (1, 1)) == (2 + 1j, 2 + 1j) and run(QUIET, (1, -1)) == (2 - 1j, -(2 - 1j))
    assert times(flip(QUIET), QUIET) == times(QUIET, flip(QUIET)) == [[5, 0], [0, 5]]
    assert flip(QUIET) != QUIET and abs(2 + 1j) ** 2 != 1 and size(run(QUIET, (1, 0))) == 5
    assert run(WOBBLE, (1, 0)) == (1, 0) and run(WOBBLE, (1, 1)) == (2, 2)
    assert dot(*AXES) == 0 and dot(*SKEW) == 1 and not normal(WOBBLE)
    # the push (0, 1) and its pieces
    good, bad = pieces((0, 1), AXES), pieces((0, 1), SKEW)
    assert good == ((F(1, 2), F(1, 2)), (F(-1, 2), F(1, 2))) and [size(p) for p in good] == [F(1, 2), F(1, 2)]
    assert bad == ((-1, 0), (1, 1)) and [size(p) for p in bad] == [1, 2]
    for x in range(-4, 5):
        for y in range(-4, 5):
            assert sum(size(p) for p in pieces((x, y), AXES)) == size((x, y))
            assert sum(size(p) for p in pieces((x, y), SKEW)) - size((x, y)) == 2 * y * y - 2 * x * y
    # the corner: an upper triangular plate a t over 0 d gives |a|^2 and |a|^2 + |t|^2 at the first dial
    for a in (1, 2, 1j, 2 + 1j):
        for t in (0, 1, 1j, 3 - 2j):
            for d in (0, 1, 2 - 1j):
                m = [[a, t], [0, d]]
                more = size(run(flip(m), (1, 0))) - size(run(m, (1, 0)))
                assert abs(more - abs(t) ** 2) < 1e-9 and (more == 0) == (t == 0)
                assert normal(m) == (t == 0)
    assert (size(run(WOBBLE, (1, 0))), size(run(flip(WOBBLE), (1, 0)))) == (1, 2)
    # split, stretch, add
    assert run(PLATE, (1, 1)) == (3, 3) and run(PLATE, (1, -1)) == (1, -1)
    assert pieces((3, 1), AXES) == ((2, 2), (1, -1)) and run(PLATE, (3, 1)) == (7, 5) == (6 + 1, 6 - 1)
    ten = PLATE
    for _ in range(9):
        ten = times(ten, PLATE)
    assert 3 ** 10 == 59049 and run(ten, (3, 1)) == (2 * 59049 + 1, 2 * 59049 - 1) == (118099, 118097)
    assert ten == [[(59049 + 1) // 2, (59049 - 1) // 2], [(59049 - 1) // 2, (59049 + 1) // 2]]
    p1, p2 = [[F(1, 2), F(1, 2)], [F(1, 2), F(1, 2)]], [[F(1, 2), F(-1, 2)], [F(-1, 2), F(1, 2)]]
    assert times(p1, p2) == [[0, 0], [0, 0]] and [[3 * x + y for x, y in zip(r, s, strict=True)] for r, s in zip(p1, p2, strict=True)] == PLATE
    assert run(p1, (3, 1)) == (2, 2) and run(p2, (3, 1)) == (1, -1) and (size((2, 2)), size((1, -1)), size((3, 1))) == (8, 2, 10)
    # averages: for PLATE never outside 1 and 3; for WOBBLE above 2
    pushes = [(x, y) for x in range(-9, 10) for y in range(-9, 10) if x or y]
    assert all(1 <= reading(PLATE, v) <= 3 for v in pushes)
    assert reading(WOBBLE, (1, 2)) == F(11, 5) and run(WOBBLE, (1, 2)) == (3, 4)
    assert reading(PLATE, (3, 1)) == F(26, 10) == F(8 * 3 + 2 * 1, 10)
    # think about it: 0 1 over -1 0
    q = [[0, 1], [-1, 0]]
    assert normal(q) and run(q, (1, 1j)) == tuple(1j * x for x in (1, 1j)) and run(q, (1, -1j)) == tuple(-1j * x for x in (1, -1j))
    assert dot((1, 1j), (1, -1j)) == 0
    print('ok')
