"""The sums of A2 2.4: the three dials of the kettle, the scale that errs twice, the book on its spine, and the ramp."""
from fractions import Fraction
from itertools import product

MOMENTS = [(5, 4, 7), (2, 4, 7), (9, 1, 7)]
TRUE = (3, 4, 6, 9)
BUCKET = (2, 2, 2, 2)
SPRING = (0, 1, 2, 3)
RAMP = [(2, 1, 2), (2, 5, 2)]


def add(u, v):
    return tuple(a + b for a, b in zip(u, v, strict=True))


def sub(u, v):
    return tuple(a - b for a, b in zip(u, v, strict=True))


def first(v):
    """What the first curtain leaves: the numbers after the first."""
    return tuple(v[1:])


def steps(row):
    return tuple(b - a for a, b in zip(row, row[1:], strict=False))


def rank(rows):
    m, r = [[Fraction(x) for x in row] for row in rows], 0
    for c in range(len(m[0]) if m else 0):
        k = next((i for i in range(r, len(m)) if m[i][c]), None)
        if k is None:
            continue
        m[r], m[k] = m[k], m[r]
        for i in range(len(m)):
            if i != r and m[i][c]:
                q = m[i][c] / m[r][c]
                m[i] = [a - q * b for a, b in zip(m[i], m[r], strict=True)]
        r += 1
    return r


def meet(u, w):
    """The dimension of the intersection of two spans, found as the kernel of (a, b) to a u - b w."""
    return len(u) + len(w) - rank(u + w)


def meet_mod(u, w, p=5):
    """The same over the clock with five hours, by a count of all vectors."""
    def span(rows):
        return {tuple(sum(c * r[i] for c, r in zip(cs, rows, strict=True)) % p for i in range(len(rows[0]))) for cs in product(range(p), repeat=len(rows))}
    n, k = len(span(u) & span(w)), 0
    while p ** k < n:
        k += 1
    assert p ** k == n
    return k


if __name__ == '__main__':
    one = [first(v) for v in MOMENTS]
    two = [first(v) for v in one]
    assert one == [(4, 7), (4, 7), (1, 7)] and two == [(7,)] * 3
    # two people take two triples of one coset
    assert sub(MOMENTS[0], MOMENTS[1]) == (3, 0, 0)
    # sizes: 3 - 1 = 2, 2 - 1 = 1, 3 - 2 = 1
    e1, e2, e3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    assert rank([e1]) == 1 and rank([e1, e2]) == 2 and rank([first(e1), first(e2)]) == 1 and rank([first(e) for e in (e1, e2, e3)]) == 2
    # without U in W: one name (4, 7), but two different names after the other curtain
    assert one[0] == one[1] and [(v[0], v[2]) for v in MOMENTS[:2]] == [(5, 7), (2, 7)]
    # the scale
    b, c = add(TRUE, BUCKET), add(add(TRUE, BUCKET), SPRING)
    assert (b, c) == ((5, 6, 8, 11), (5, 7, 10, 14)) and add(BUCKET, SPRING) == (2, 3, 4, 5)
    assert [steps(r) for r in (TRUE, b, c)] == [(1, 2, 3), (1, 2, 3), (2, 3, 4)] and {steps(steps(r)) for r in (TRUE, b, c)} == {(1, 1)}
    units = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    assert [rank([f(u) for u in units]) for f in (steps, lambda r: steps(steps(r)), lambda r: steps(steps(steps(r))))] == [3, 2, 1]
    rows = list(product(range(-2, 3), repeat=4))
    assert all((steps(r) == (0, 0, 0)) == (len(set(r)) == 1) for r in rows)
    assert all((steps(steps(r)) == (0, 0)) == (len(set(steps(r))) == 1) for r in rows)
    assert steps(steps(steps(TRUE))) == (0,)
    # the book: the page y = z, and two planes without the spine whose shadow is everything
    box = list(product(range(-4, 5), repeat=3))
    assert (5, 4, 4) in {(5, 4, 4)} and first((5, 4, 4)) == (4, 4)
    assert {first(v) for v in box if v[1] == v[2]} == {(k, k) for k in range(-4, 5)}
    small = set(product(range(-2, 3), repeat=2))
    assert small <= {first(v) for v in box if v[0] == 0} and small <= {first(v) for v in box if v[0] == v[1] + v[2]}
    # the ramp z = x and the floor z = 0
    u, w = [(1, 0, 1), (0, 1, 0)], [(1, 0, 0), (0, 1, 0)]
    assert all(z == x for x, y, z in RAMP) and sub(RAMP[1], RAMP[0]) == (0, 4, 0)
    assert meet(u, w) == meet_mod(u, w) == 1 and rank(u + w) == 3 and 2 - 1 == 3 - 2
    # a chalk line on the floor: nothing on both sides
    k = [(1, 0, 0)]
    assert rank(k) - meet(k, w) == rank(k + w) - rank(w) == 0
    # question 1
    a, d = [(1, 0, 0, 0), (0, 1, 0, 0)], [(0, 1, 0, 0), (0, 0, 1, 0)]
    assert meet(a, d) == meet_mod(a, d) == 1 and rank(a + d) == 3
    print('ok')
