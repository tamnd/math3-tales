"""Numbers of the workshop of A2 Chapter 12: turned rows, six coins, a card in the corner of a box, and the puzzles."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, isclose, sqrt

# the corners of a square card with side 3 in the corner of a box, one unit is 3 cm: lowest corner, left, right, top
A, U, V = (0, 0, 2), (1, 2, 2), (2, 1, -2)
# the experiment of the postcard: length, width, foot on the floor, height on the wall, in cm
CARD = (15, 10, 6, 8)
PLATE = ((3, 0), (4, 5))


def rounds(n):
    """The exchanges of neighbours that turn a row of n round: every second pair in turn, in n rounds."""
    row, out = list(range(1, n + 1)), []
    for r in range(n):
        swaps = list(range(r % 2, n - 1, 2))
        for i in swaps:
            row[i], row[i + 1] = row[i + 1], row[i]
        out.append((swaps, tuple(row)))
    return out


def crossings(row):
    return sum(a > b for a, b in combinations(row, 2))


def turned(n):
    return comb(n, 2)


def label(u, v):
    return tuple(u[i] * v[j] - u[j] * v[i] for i, j in combinations(range(len(u)), 2))


def test(p):
    p12, p13, p14, p23, p24, p34 = p
    return p12 * p34 - p13 * p24 + p14 * p23


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def det(m):
    return sum((-1) ** crossings(p) * prod(m[i][p[i]] for i in range(len(m))) for p in permutations(range(len(m))))


def prod(xs):
    out = 1
    for x in xs:
        out *= x
    return out


def wedge(a, b):
    """The product of two mixtures {increasing places: number}."""
    out = {}
    for (s, x), (t, y) in product(a.items(), b.items()):
        if not set(s) & set(t):
            k = tuple(sorted(s + t))
            out[k] = out.get(k, 0) + (-1) ** crossings(s + t) * x * y
    return {k: v for k, v in out.items() if v}


if __name__ == '__main__':
    for n in range(1, 11):
        done = rounds(n)
        assert done[-1][1] == tuple(range(n, 0, -1)) and sum(len(s) for s, _ in done) == turned(n) == crossings(range(n, 0, -1))
    assert [turned(n) for n in range(1, 10)] == [0, 1, 3, 6, 10, 15, 21, 28, 36]
    assert ''.join('+-'[turned(n) % 2] for n in range(1, 10)) == '+--++--++'
    assert turned(100) == 4950
    # six coins, heads 1 and tails 0
    throws = list(product((0, 1), repeat=6))
    good = [p for p in throws if test(p) == 0]
    assert len(throws) == 64 and len(good) == 33 and (0,) * 6 in good
    assert sum(p[0] * p[5] + p[1] * p[4] + p[2] * p[3] == 0 for p in throws) == 27
    dice = sum(test(p) == 0 for p in product(range(1, 7), repeat=6))
    print('dice', dice, 6 ** 6, dice / 6 ** 6)
    assert test((1, 1, 0, 0, 1, 1)) == 0 and label((1, 0, 0, -1), (0, 1, 1, 0)) == (1, 1, 0, 0, 1, 1)
    # the card in the corner
    p = label(U, V)
    assert dot(U, U) == dot(V, V) == 9 and dot(U, V) == 0 and p == (-3, -6, -6) and sum(x * x for x in p) == 81
    corners = [A, tuple(map(sum, zip(A, U, strict=True))), tuple(map(sum, zip(A, V, strict=True))), tuple(map(sum, zip(A, U, V, strict=True)))]
    assert corners == [(0, 0, 2), (1, 2, 4), (2, 1, 0), (3, 3, 2)]
    length, width, foot, high = CARD
    assert foot ** 2 + high ** 2 == width ** 2 and (length * foot, length * high, length * width) == (90, 120, 150) and 90 ** 2 + 120 ** 2 == 150 ** 2
    # puzzles
    assert label((1, 2), (3, 4)) == (-2,) == label((1, 0), (0, -2)) and label((1, 0), (5, -2)) == (-2,)
    assert crossings((3, 5, 1, 2, 4)) == 5
    assert test((1, 2, 3, 4, 5, -2)) == 0 and label((1, 0, -4, -5), (0, 1, 2, 3)) == (1, 2, 3, 4, 5, -2)
    bags = list(combinations_with_replacement('abcd', 3))
    assert [sum(len(set(b)) == k for b in bags) for k in (1, 2, 3)] == [4, 12, 4] and len(bags) == 20
    for c in (2, -2):
        m = [[c * (i == j) for j in range(3)] for i in range(3)]
        sheets = [[det([[m[i][j] for j in cols] for i in rows]) for cols in combinations(range(3), 2)] for rows in combinations(range(3), 2)]
        assert sheets == [[4, 0, 0], [0, 4, 0], [0, 0, 4]] and det(m) == c ** 3 and det(sheets) == 64 == det(m) ** 2
    assert label((1, 1, 1), (1, 2, 3)) == (1, 2, 1) and 3 * 14 - 6 ** 2 == 6 == 1 + 4 + 1
    a, b, c = 3, 6, 6
    assert 3 * (a * a + b * b + c * c) - (a + b + c) ** 2 == (a - b) ** 2 + (b - c) ** 2 + (a - c) ** 2
    # three equal shadows: a square card that is upright to (1, 1, 1), its sides along (1, -1, 0) and (1, 1, -2)
    equal = label((1, -1, 0), (1, 1, -2))
    assert dot((1, -1, 0), (1, 1, -2)) == 0 and {abs(x) for x in equal} == {2}
    assert a + b + c == 15 and 15 < 9 * sqrt(3) and isclose(9 * sqrt(3), 15.588, abs_tol=.001)
    w = {(1, 2): 1, (3, 4): 1, (5, 6): 1}
    assert wedge(wedge(w, w), w) == {(1, 2, 3, 4, 5, 6): 6} and wedge(wedge({(1, 2): 1, (3, 4): 1}, {(1, 2): 1, (3, 4): 1}), {(1, 2): 1, (3, 4): 1}) == {}
    # the next door
    assert det(PLATE) == 15 and [dot(c, c) for c in zip(*PLATE, strict=True)] == [25, 25] and Fraction(15, 25) < 1
    print('A2 12.8: ok')
