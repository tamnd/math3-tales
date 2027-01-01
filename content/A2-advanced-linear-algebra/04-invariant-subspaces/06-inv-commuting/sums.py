"""The numbers of A2 4.6: the lever and the crank, and pairs of machines that do and do not commute. All sums are exact."""
from fractions import Fraction
from itertools import product

LEVER = ((1, 0, 0), (0, 1, 0), (0, 0, 2))         # S: doubles the third number
CRANK = ((0, 1, 0), (1, 0, 0), (0, 0, 3))         # T: changes the first two over and trebles the third
MARK = (1, 0, 1)
GOOD = ((1, 1, 0), (1, -1, 0), (0, 0, 1))         # rods that suit both
PUSH, STRETCH = ((1, 1), (0, 1)), ((1, 0), (0, 2))
PUSH2 = ((1, 2), (0, 1))


def apply(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def times(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)) for row in a)


def number(m, v):
    """The eigenvalue of m on the line of v, or None if the line is not kept."""
    w = apply(m, v)
    k = next(i for i, x in enumerate(v) if x)
    q = Fraction(w[k], v[k])
    return q if all(q * x == y for x, y in zip(v, w, strict=True)) else None


def vectors(n, r=3):
    return [v for v in product(range(-r, r + 1), repeat=n) if any(v)]


if __name__ == '__main__':
    assert apply(LEVER, MARK) == (1, 0, 2) and apply(CRANK, (1, 0, 2)) == (0, 1, 6)
    assert apply(CRANK, MARK) == (0, 1, 3) and apply(LEVER, (0, 1, 3)) == (0, 1, 6)
    both_ways = times(LEVER, CRANK)
    assert both_ways == times(CRANK, LEVER) and all(apply(both_ways, (x, y, z)) == (y, x, 6 * z) for x, y, z in vectors(3))
    # a pair that tells who was first
    assert apply(PUSH, (0, 1)) == (1, 1) and apply(STRETCH, (1, 1)) == (1, 2)
    assert apply(STRETCH, (0, 1)) == (0, 2) and apply(PUSH, (0, 2)) == (2, 2)
    assert times(STRETCH, PUSH) != times(PUSH, STRETCH)
    # the rooms of the lever are kept by the crank; the lines of STRETCH are not all kept by PUSH
    for v in vectors(3):
        if number(LEVER, v) is not None:
            assert apply(LEVER, apply(CRANK, v)) == tuple(number(LEVER, v) * x for x in apply(CRANK, v))
    assert number(LEVER, (1, 0, 0)) == 1 and number(CRANK, (1, 0, 0)) is None
    assert number(STRETCH, (0, 1)) == 2 and number(PUSH, (0, 1)) is None
    assert [number(LEVER, g) for g in GOOD] == [1, 1, 2] and [number(CRANK, g) for g in GOOD] == [1, -1, 3]
    # the good rods on the floor come from any rod: T + I and T - I
    assert tuple(a + b for a, b in zip(apply(CRANK, (1, 0, 0)), (1, 0, 0), strict=True)) == (1, 1, 0)
    assert tuple(b - a for a, b in zip(apply(CRANK, (1, 0, 0)), (1, 0, 0), strict=True)) == (1, -1, 0)
    # a shared nested set is not enough: both plates are upper triangular with the ordinary rods, and yet they do not commute
    assert PUSH[1][0] == STRETCH[1][0] == 0
    shared = {Fraction(v[1], v[0]) if v[0] else None for v in vectors(2, 5) if number(PUSH, v) is not None and number(STRETCH, v) is not None}
    assert shared == {0}
    # two pushes commute and have one line between them
    assert times(PUSH, PUSH2) == times(PUSH2, PUSH) == ((1, 3), (0, 1))
    assert {v[1] for v in vectors(2, 5) if number(PUSH, v) is not None} == {0} == {v[1] for v in vectors(2, 5) if number(PUSH2, v) is not None}
    # the questions
    for a, b, c, d in product(range(-2, 3), repeat=4):
        m = ((a, b), (c, d))
        assert (times(m, STRETCH) == times(STRETCH, m)) == (b == c == 0)
    s, t = ((0, 1), (1, 0)), ((3, 5), (5, 3))
    assert times(s, t) == times(t, s) == ((5, 3), (3, 5))
    assert [number(s, v) for v in ((1, 1), (1, -1))] == [1, -1] and [number(t, v) for v in ((1, 1), (1, -1))] == [8, -2]
    print('ok')
