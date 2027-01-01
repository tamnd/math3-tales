"""The numbers of the workshop of A2 Chapter 4: five machines, a slice of toast, two plates with four rods, nine puzzles."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd

MACHINES = {'A': ((2, 1), (1, 2)), 'B': ((3, 1), (-1, 1)), 'C': ((1, -1), (1, 1)), 'D': ((2, 0), (0, 2)), 'E': ((1, 2), (1, 0))}
# the sixteen directions with whole numbers up to 3, from the right over the top to the left
WAYS = sorted({(x, y) for x, y in product(range(-3, 4), range(4)) if gcd(x, y) == 1 and (y or x > 0)}, key=lambda v: -Fraction(v[0], v[1]) if v[1] else -99)
TURN, FLIP = ((0, -1), (1, 0)), ((-1, 0), (0, 1))
CORNER = (1, 1)                                    # the bitten corner, at the upper right
FOUR = ((3, 0, 4, 0), (0, 2, 7, 6), (0, 0, 1, 0), (1, 0, 0, 5))
TWO = ((1, 3, 0, -1), (0, 4, 1, 0), (0, 0, 6, 0), (1, 0, 0, 1))


def apply(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def times(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)) for row in a)


def number(m, v):
    """The eigenvalue on the line of v, or None if the line is not kept."""
    w = apply(m, v)
    k = next(i for i, x in enumerate(v) if x)
    q = Fraction(w[k], v[k])
    return q if all(q * x == y for x, y in zip(v, w, strict=True)) else None


def side(m, v):
    """0 if the answer lies on the line of v, positive if it lies to the left of it, negative if it lies to the right."""
    p, q = apply(m, v)
    return v[0] * q - v[1] * p


def kept(m):
    return [v for v in WAYS if number(m, v) is not None]


def shuffled(m, order):
    return tuple(tuple(m[i][j] for j in order) for i in order)


def below(m):
    """How many numbers below the main diagonal are not 0."""
    return sum(1 for i in range(len(m)) for j in range(i) if m[i][j])


def rank(rows):
    rows, r = [list(map(Fraction, row)) for row in rows], 0
    for c in range(len(rows[0])):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        for i in range(r + 1, len(rows)):
            q = rows[i][c] / rows[r][c]
            rows[i] = [a - q * b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


if __name__ == '__main__':
    assert len(WAYS) == 16 and WAYS[0] == (1, 0) and WAYS[8] == (0, 1)
    assert [len(kept(m)) for m in MACHINES.values()] == [2, 1, 0, 16, 2]
    assert kept(MACHINES['A']) == [(1, 1), (-1, 1)] and kept(MACHINES['B']) == [(-1, 1)] and kept(MACHINES['E']) == [(2, 1), (-1, 1)]
    assert [number(MACHINES['E'], v) for v in ((2, 1), (-1, 1))] == [2, -1] and number(MACHINES['B'], (1, -1)) == 2
    assert [apply(m, (2, 1)) for m in MACHINES.values()] == [(5, 4), (7, -1), (1, 3), (4, 2), (4, 2)]
    assert apply(MACHINES['A'], (1, 2)) == (4, 5) and (side(MACHINES['A'], (2, 1)), side(MACHINES['A'], (1, 2))) == (3, -3)
    # the formulas of the answers, for all marks with small whole numbers
    for x, y in product(range(-5, 6), repeat=2):
        assert [side(m, (x, y)) for m in MACHINES.values()] == [x * x - y * y, -(x + y) ** 2, x * x + y * y, 0, (x - 2 * y) * (x + y)]
    # no other line is kept: the characteristic polynomials x^2 - tr x + det have exactly these roots
    poly = {k: (-(m[0][0] + m[1][1]), m[0][0] * m[1][1] - m[0][1] * m[1][0]) for k, m in MACHINES.items()}
    assert poly == {'A': (-4, 3), 'B': (-4, 4), 'C': (-2, 2), 'D': (-4, 4), 'E': (-1, -2)} and 2 * 2 - 4 * 2 < 0
    # the toast
    assert apply(TURN, CORNER) == (-1, 1) and apply(FLIP, (-1, 1)) == (1, 1)
    assert apply(FLIP, CORNER) == (-1, 1) and apply(TURN, (-1, 1)) == (-1, -1)
    half = times(TURN, TURN)
    assert times(half, FLIP) == times(FLIP, half) and times(times(TURN, half), FLIP) != times(FLIP, times(TURN, half))
    other = ((1, 0), (0, -1))
    assert times(other, FLIP) == times(FLIP, other) == half
    table = [(TURN, FLIP), (half, FLIP), (times(TURN, half), FLIP), (FLIP, other)]
    ends = [(apply(b, apply(a, CORNER)), apply(a, apply(b, CORNER))) for a, b in table]
    assert ends == [((1, 1), (-1, -1)), ((1, -1), (1, -1)), ((-1, -1), (1, 1)), ((-1, -1), (-1, -1))]
    # the order of four rods
    good = [o for o in permutations(range(4)) if below(shuffled(FOUR, o)) == 0]
    assert good == [(1, 3, 0, 2)] and shuffled(FOUR, good[0]) == ((2, 6, 0, 7), (0, 5, 1, 0), (0, 0, 3, 4), (0, 0, 0, 1)) and below(FOUR) == 1
    assert min(below(shuffled(TWO, o)) for o in permutations(range(4))) == 1
    assert shuffled(TWO, (0, 3, 1, 2)) == ((1, -1, 3, 0), (1, 1, 0, 0), (0, 0, 4, 1), (0, 0, 0, 6))
    assert sum(1 for i in range(4) for j in range(i) if (2, 4, 1, 3)[j] > (2, 4, 1, 3)[i]) == 3
    # puzzle 1: a plate is the sum of a plate that is its own mirror image and one that turns into its opposite
    half_sum, half_gap = ((1, 4), (4, 5)), ((0, 2), (-2, 0))
    assert tuple(tuple(a + b for a, b in zip(r, q, strict=True)) for r, q in zip(half_sum, half_gap, strict=True)) == ((1, 6), (2, 5))
    # puzzle 2: rooms of diag(1, 2, 3) among many small lines and planes
    d = ((1, 0, 0), (0, 2, 0), (0, 0, 3))
    small = [v for v in product(range(-2, 3), repeat=3) if any(v)]
    lines = {v for v in small if number(d, v) is not None and max(v) > 0 and gcd(*v) == 1 and next(x for x in v if x) > 0}
    assert lines == {(1, 0, 0), (0, 1, 0), (0, 0, 1)}
    def dot(a, b):
        return sum(x * y for x, y in zip(a, b, strict=True))
    upright = [n for n in small if gcd(*n) == 1 and next(x for x in n if x) > 0]
    planes = {n for n in upright if all(dot(n, apply(d, v)) == 0 for v in small if dot(n, v) == 0)}
    assert planes == lines and 1 + 3 + 3 + 1 == 8
    # puzzle 3 and 4: projections on sums of the coordinate lines commute, and the product goes on the common part
    def onto(c, n=5):
        return tuple(tuple(int(i == j and i in c) for j in range(n)) for i in range(n))
    for a, b in product((c for k in range(6) for c in combinations(range(5), k)), repeat=2):
        assert times(onto(a), onto(b)) == onto(set(a) & set(b)) and rank(onto(a)) == len(a) == sum(onto(a)[i][i] for i in range(5))
    # puzzle 4: such a projection exists
    F = Fraction
    p = ((F(3, 4), 0, F(3, 16), 0), (0, F(1, 2), 0, F(1, 2)), (1, 0, F(1, 4), 0), (0, F(1, 2), 0, F(1, 2)))
    assert times(p, p) == p and rank(p) == 2 == sum(p[i][i] for i in range(4))
    # puzzle 6
    m = ((0, 1, 1), (1, 0, 1), (1, 1, 0))
    assert number(m, (1, 1, 1)) == 2 and all(number(m, v) == -1 for v in small if sum(v) == 0)
    # puzzle 7
    n = ((1, -1), (1, -1))
    assert times(n, n) == ((0, 0), (0, 0)) and apply(n, (1, 0)) == (1, 1) and apply(n, (1, 1)) == (0, 0)
    # puzzle 8: each number of the list makes the plate minus that number singular, and the trace and the determinant agree
    big = ((2, 1, 7, 8), (1, 2, 5, 6), (0, 0, 0, 1), (0, 0, 1, 0))
    assert all(rank([[x - k * (i == j) for j, x in enumerate(row)] for i, row in enumerate(big)]) < 4 for k in (3, 1, -1))
    assert sum(big[i][i] for i in range(4)) == 3 + 1 + 1 - 1 and (2 * 2 - 1 * 1) * (0 * 0 - 1 * 1) == -3
    # puzzle 5: x^2 - x - 1 has no fraction as a root, since 5 is not the square of a fraction
    assert all(a * a != 5 * b * b for a in range(1, 300) for b in range(1, 300))
    print('ok')
