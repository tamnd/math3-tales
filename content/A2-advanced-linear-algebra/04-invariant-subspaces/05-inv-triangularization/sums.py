"""The numbers of A2 4.5: machines with one line, with three nested cupboards, and with no line at all. All sums are exact."""
from fractions import Fraction
from itertools import product

ONE = ((3, 1), (-1, 1))                           # only the line of (1, -1) stays
V1, V2, V2B = (1, -1), (1, 0), (2, 0)
THREE = ((1, 1, 0), (-1, 3, 0), (1, -1, 2))       # the machine with three cupboards
RODS = ((0, 0, 1), (1, 1, 0), (1, 0, 0))
TURN = ((0, -1), (1, 0))
ROOT = ((0, 2), (1, 0))                           # x^2 - 2: no fraction is a root
POLISHED = ((2, 1), (1, 2))                       # the machine of 4.4
CRATES = ((1, -1, 1), (1, 1, 0), (0, 0, 2))       # the machine of 4.3


def apply(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def times(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)) for row in a)


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([row[:j] + row[j + 1:] for row in m[1:]]) for j in range(len(m)))


def address(v, rods):
    """The numbers of v, measured with the given rods (Cramer)."""
    m = tuple(zip(*rods, strict=True))
    q, out = det(m), []
    for j in range(len(rods)):
        x = Fraction(det([row[:j] + (v[i],) + row[j + 1:] for i, row in enumerate(m)]), q)
        out.append(int(x) if x.denominator == 1 else x)
    return tuple(out)


def plate(m, rods):
    return tuple(zip(*(address(apply(m, r), rods) for r in rods), strict=True))


def poly(m, x):
    """The value of the characteristic polynomial at x."""
    return det([[x * (i == j) - m[i][j] for j in range(len(m))] for i in range(len(m))])


def lines(m, r=6):
    """All directions with small whole numbers that the machine m of size 2 keeps."""
    keep = {}
    for v in product(range(-r, r + 1), repeat=2):
        w = apply(m, v)
        if any(v) and v[0] * w[1] == v[1] * w[0]:
            keep[Fraction(v[1], v[0]) if v[0] else None] = v
    return set(keep)


if __name__ == '__main__':
    assert apply(ONE, V1) == (2, -2) and apply(ONE, V2) == (3, -1) and lines(ONE) == {-1}
    assert plate(ONE, (V1, V2)) == ((2, 1), (0, 2)) and plate(ONE, (V1, V2B)) == ((2, 2), (0, 2)) and apply(ONE, V2B) == (6, -2)
    p, q = ((1, 1), (-1, 0)), ((2, 1), (0, 2))
    assert times(ONE, p) == times(p, q)
    for x in range(-6, 7):
        assert poly(ONE, x) == (x - 2) ** 2 == x * x - 4 * x + 4 and poly(TURN, x) == x * x + 1 and poly(ROOT, x) == x * x - 2
        assert poly(THREE, x) == (x - 2) ** 3
    # three cupboards
    assert [apply(THREE, r) for r in RODS] == [(0, 0, 2), (2, 2, 0), (1, -1, 1)]
    assert plate(THREE, RODS) == ((2, 0, 1), (0, 2, -1), (0, 0, 2))
    small = tuple(row[:2] for row in THREE[:2])
    assert small == ((1, 1), (-1, 3)) and apply(small, (1, 1)) == (2, 2)
    assert tuple(a - b + 2 * c for a, b, c in zip(*RODS, strict=True)) == (1, -1, 1)
    # not three lines side by side: then every mark would be doubled
    assert apply(THREE, (1, 0, 0)) != (2, 0, 0)
    # the quarter turn: no line with real numbers, two lines with complex numbers
    assert lines(TURN) == set() and lines(ROOT) == set() and apply(TURN, apply(TURN, (5, 3))) == (-5, -3)
    assert apply(TURN, (1, -1j)) == (1j, 1) == tuple(1j * x for x in (1, -1j))
    assert apply(TURN, (1, 1j)) == (-1j, 1) == tuple(-1j * x for x in (1, 1j))
    assert all(a * a != 2 * b * b for a in range(1, 200) for b in range(1, 200))
    # one complex vector of the crate machine gives the two rods of the floor
    z = (1, -1j, 0)
    assert apply(CRATES, z) == tuple((1 + 1j) * x for x in z)
    re, im = tuple(complex(x).real for x in z), tuple(complex(x).imag for x in z)
    assert re == (1, 0, 0) and im == (0, -1, 0) and apply(CRATES, (1, 0, 0)) == (1, 1, 0) and apply(CRATES, (0, -1, 0)) == (1, -1, 0)
    # the questions
    assert plate(POLISHED, ((1, -1), (0, 1))) == ((1, 1), (0, 3)) and plate(POLISHED, ((1, 1), (0, 1))) == ((3, 1), (0, 1))
    m = ((5, 7, 9), (0, -1, 4), (0, 0, 5))
    assert all(poly(m, x) == (x - 5) ** 2 * (x + 1) for x in range(-5, 8)) and det(m) == -25 and 5 - 1 + 5 == 9
    a = ((4, -1), (1, 2))
    assert all(poly(a, x) == (x - 3) ** 2 for x in range(-4, 9)) and apply(a, (1, 1)) == (3, 3) and lines(a) == {1}
    assert apply(a, (1, 0)) == (4, 1) and plate(a, ((1, 1), (1, 0))) == ((3, 1), (0, 3))
    print('ok')
