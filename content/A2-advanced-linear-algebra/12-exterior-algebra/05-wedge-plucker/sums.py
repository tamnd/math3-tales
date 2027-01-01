"""Numbers of A2 12.5: labels of planes, the way back from a label, and the test with three products."""
from fractions import Fraction
from itertools import combinations, product

U3, V3 = (1, 2, 0), (0, 1, 3)
U4, V4 = (1, 0, 1, 2), (0, 1, 3, 1)
LONELY = (1, 0, 0, 0, 0, 1)
# other edges in the plane of U3 and V3, each as (a, b) for a*U3 + b*V3
CHANGES = (((1, 0), (0, 1)), ((1, 1), (0, 1)), ((2, 0), (0, 1)), ((1, 1), (1, -1)))


def label(u, v):
    return tuple(u[i] * v[j] - u[j] * v[i] for i, j in combinations(range(len(u)), 2))


def mix(c, u, v):
    return tuple(c[0] * x + c[1] * y for x, y in zip(u, v, strict=True))


def products(p):
    """The three products of the test, with their signs."""
    p12, p13, p14, p23, p24, p34 = p
    return p12 * p34, -p13 * p24, p14 * p23


def test(p):
    return sum(products(p))


def back(p):
    """The edges (1, 0, a, b) and (0, 1, c, d) for a label whose first number is not 0."""
    p12, p13, p14, p23, p24, _ = (Fraction(x, p[0]) for x in p)
    return (1, 0, -p23, -p24), (0, 1, p13, p14)


def proportional(p, q):
    return all(a * d == b * c for (a, b), (c, d) in combinations(list(zip(p, q, strict=True)), 2))


if __name__ == '__main__':
    assert label(U3, V3) == (1, 3, 6)
    # the same plane, other edges
    seen = []
    for c, d in CHANGES:
        det = c[0] * d[1] - c[1] * d[0]
        p = label(mix(c, U3, V3), mix(d, U3, V3))
        assert p == tuple(det * x for x in (1, 3, 6))
        seen.append((mix(c, U3, V3), mix(d, U3, V3), det, p))
    assert seen[1][:2] == ((1, 3, 3), (0, 1, 3)) and [s[2] for s in seen] == [1, 1, 2, -2]
    assert seen[2][0] == (2, 4, 0) and seen[2][3] == (2, 6, 12)
    assert seen[3] == ((1, 3, 3), (1, 1, -3), -2, (-2, -6, -12))
    # three dimensions: the way back
    assert label((1, 0, -6), (0, 1, 3)) == (1, 3, 6)
    for p, q, r in product(range(-2, 3), repeat=3):
        if p:
            assert label((1, 0, Fraction(-r, p)), (0, p, q)) == (p, q, r)
        elif q:
            assert label((1, Fraction(r, q), 0), (0, 0, q)) == (p, q, r)
        else:
            assert label((0, 1, 0), (0, 0, r)) == (p, q, r)
    # four dimensions
    sheet = label(U4, V4)
    assert sheet == (1, 3, 1, -1, -2, -5) and products(sheet) == (-5, 6, -1) and test(sheet) == 0 and back(sheet) == (U4, V4)
    for a, b, c, d in product(range(-2, 3), repeat=4):
        assert label((1, 0, a, b), (0, 1, c, d)) == (1, c, d, -a, -b, a * d - b * c)
        # the tidy edges that begin in the place 13
        other = label((1, a, 0, b), (0, c, 1, d))
        assert other == (c, 1, d, a, a * d - b * c, -b) and test(other) == 0
    assert label((1, 3, 0, 0), (0, 0, 1, 2)) == (0, 1, 2, 3, 6, 0)
    assert back(LONELY) == ((1, 0, 0, 0), (0, 1, 0, 0)) and label(*back(LONELY)) == (1, 0, 0, 0, 0, 0)
    assert products(LONELY) == (1, 0, 0)
    # the test finds exactly the labels of sheets: all labels with numbers -1, 0, 1 against all sheets with edges -1, 0, 1,
    # and by the way back from a place that is not 0
    small = list(product((-1, 0, 1), repeat=4))
    made = {label(u, v) for u, v in combinations(small, 2)}
    assert all(test(p) == 0 for p in made)
    pairs = list(combinations(range(4), 2))
    for p in product((-1, 0, 1), repeat=6):
        if not any(p):
            continue
        up = dict(zip(pairs, p, strict=True))
        full = up | {(j, i): -x for (i, j), x in up.items()} | {(i, i): 0 for i in range(4)}
        a, b = next(k for k, x in zip(pairs, p, strict=True) if x)
        q = Fraction(full[a, b])
        u, v = tuple(full[a, j] / q for j in range(4)), tuple(full[b, j] for j in range(4))
        assert (label(u, v) == p or label(u, v) == tuple(-x for x in p)) == (test(p) == 0)
    # two hinged sheets make one
    assert tuple(x + y for x, y in zip(label((1, 0, 0), (0, 1, 0)), label((1, 0, 0), (0, 0, 1)), strict=True)) == label((1, 0, 0), (0, 1, 1))
    # questions
    one = label((1, 1, 0, 0), (0, 0, 1, 1))
    assert one == (0, 1, 1, 1, 1, 0) and products(one) == (0, -1, 1)
    assert label((1, 0, 0, 0), (0, 1, 1, 1)) == (1, 1, 1, 0, 0, 0) and test((1, 1, 1, 0, 0, 0)) == 0 and test((0, 1, 0, 0, 1, 0)) == -1
    assert [x for x in range(-30, 30) if test((2, 6, 2, -2, -4, x)) == 0] == [-10]
    assert label(*(tuple(2 * x for x in e) for e in (U4, V4))) == tuple(4 * x for x in sheet)
    print('A2 12.5: ok')
