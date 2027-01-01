"""The numbers of A2 4.2: the tidying machine and other projections. All sums are exact."""
from fractions import Fraction
from itertools import product

RAIL = (2, 1)                                     # the rails run two steps along the wall for each step out
THINGS = {'bucket': (4, 1), 'chair': (3, 2), 'broom': (0, 1), 'cat': (5, 0)}
TRUNK = (2, 2)
RAILS = ((0, 1), (2, 1), (1, 1), (-1, 1))         # four directions for one wall
P = ((1, -2), (0, 0))                             # the plate of the tidying machine
OTHER = tuple(tuple(Fraction(a, 3) for a in row) for row in ((1, 1), (2, 2)))
RAMPS = ((1, 0, 0), (1, 1, 0), (1, 1, 1))


def tidy(place, rail=RAIL):
    """Push a place along the rail until its second number is 0."""
    steps = Fraction(place[1], rail[1])
    return tuple(int(c) if c.denominator == 1 else c for c in (p - steps * r for p, r in zip(map(Fraction, place), rail, strict=True)))


def apply(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def times(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)) for row in a)


def shares(place):
    """The three walks along the ramps that add up to the place."""
    x, y, z = place
    return tuple(tuple(k * a for a in ramp) for k, ramp in zip((x - y, y - z, z), RAMPS, strict=True))


if __name__ == '__main__':
    assert [tidy(v) for v in THINGS.values()] == [(2, 0), (-1, 0), (-2, 0), (5, 0)]
    grid = list(product(range(-4, 5), repeat=2))
    assert all(tidy(v) == apply(P, v) == (v[0] - 2 * v[1], 0) for v in grid)
    assert all(tidy(tidy(v)) == tidy(v) for v in grid) and times(P, P) == P
    # what is taken away goes to the lamp, and the two parts give the place back
    rest = ((0, 2), (0, 1))
    assert all(tuple(a + b for a, b in zip(apply(P, v), apply(rest, v), strict=True)) == v for v in grid)
    assert times(rest, rest) == rest and times(P, rest) == times(rest, P) == ((0, 0), (0, 0))
    assert apply(rest, (3, 2)) == (4, 2) and apply(P, (4, 2)) == (0, 0)
    # with the rods (1, 0) and (2, 1) the plate is diagonal
    rods, back = ((1, 2), (0, 1)), ((1, -2), (0, 1))
    assert times(rods, back) == ((1, 0), (0, 1)) and times(times(back, P), rods) == ((1, 0), (0, 0))
    assert [tidy(TRUNK, r) for r in RAILS] == [(2, 0), (-2, 0), (0, 0), (4, 0)]
    assert tidy((0, 1), (10, 1)) == (-10, 0) and tidy((0, 1), (-1, 1)) == (1, 0)
    assert all(tidy(v, (-1, 1)) == (v[0] + v[1], 0) for v in grid)
    # the push at a right angle never lengthens, the slanted one can
    assert all(tidy(v, (0, 1))[0] ** 2 <= v[0] ** 2 + v[1] ** 2 for v in grid)
    # the third question
    assert times(OTHER, OTHER) == OTHER and apply(OTHER, (1, 2)) == (1, 2) and apply(OTHER, (1, -1)) == (0, 0)
    a, b = apply(OTHER, (1, 1))
    assert (a, b) == (Fraction(2, 3), Fraction(4, 3)) and a * a + b * b == Fraction(20, 9) > 2
    assert [x for x in range(-50, 51) if x * x == x] == [0, 1]
    # three machines on the ramps
    assert shares((2, 3, 5)) == ((-1, 0, 0), (-2, -2, 0), (5, 5, 5))
    assert shares((4, 2, 1)) == ((2, 0, 0), (1, 1, 0), (1, 1, 1)) and shares((0, 1, 0)) == ((-1, 0, 0), (1, 1, 0), (0, 0, 0))
    for v in product(range(-3, 4), repeat=3):
        parts = shares(v)
        assert tuple(map(sum, zip(*parts, strict=True))) == v
        assert all(shares(parts[j])[i] == (parts[j] if i == j else (0, 0, 0)) for i in range(3) for j in range(3))
    print('ok')
