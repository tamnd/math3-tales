"""Numbers of A2 12.4: the wedge product of parcels, its signs, and three tests."""
from fractions import Fraction
from itertools import combinations, product

U, V, OUTSIDE = (1, 2, 0), (0, 1, 3), (1, 1, 1)
RODS = ((1, 1, 0), (0, 1, 1), (1, 0, -1))
OMEGA = {(1, 2): 1, (3, 4): 1}


def crossings(s, t):
    """Pairs with a larger number before a smaller one: the threads that cross when s, t is sorted."""
    return sum(a > b for a in s for b in t)


def wedge(a, b):
    """Two parcels, written as {kind: number}."""
    out = {}
    for (s, x), (t, y) in product(a.items(), b.items()):
        if not set(s) & set(t):
            key = tuple(sorted(s + t))
            out[key] = out.get(key, 0) + (-1) ** crossings(s, t) * x * y
    return {k: v for k, v in out.items() if v}


def edge(v):
    return {(i + 1,): x for i, x in enumerate(v) if x}


def times(c, a):
    return {k: c * v for k, v in a.items()}


def kinds(n):
    return [s for k in range(n + 1) for s in combinations(range(1, n + 1), k)]


def table(n=3):
    """The product of each two kinds: a pair of sign and kind, or None."""
    return [[None if set(s) & set(t) else ((-1) ** crossings(s, t), tuple(sorted(s + t))) for t in kinds(n)] for s in kinds(n)]


def rank(rows):
    rows, r = [[Fraction(x) for x in row] for row in rows], 0
    for c in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r + 1, len(rows)):
            q = rows[i][c] / rows[r][c]
            rows[i] = [x - q * y for x, y in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


if __name__ == '__main__':
    e = {s: {s: 1} for s in kinds(6)}
    # the two orders of Thursday
    assert wedge(e[2,], e[1, 3]) == wedge(e[1, 3], e[2,]) == {(1, 2, 3): -1}
    # crossings: each edge of one parcel passes each edge of the other
    for k, l in product(range(1, 4), repeat=2):
        s, t = tuple(range(1, k + 1)), tuple(range(k + 1, k + l + 1))
        assert crossings(t, s) == k * l
        if k + l <= 6:
            assert wedge(e[t], e[s]) == {s + t: (-1) ** (k * l)}
    # the rule for any two parcels in four dimensions, brackets, and the clumsy way with one exchange after the other
    for s, t in product(kinds(4), repeat=2):
        assert wedge(e[t], e[s]) == times((-1) ** (len(s) * len(t)), wedge(e[s], e[t]))
        if not set(s) & set(t):
            row, n = list(s + t), 0
            while row != sorted(row):
                i = next(i for i in range(len(row) - 1) if row[i] > row[i + 1])
                row[i], row[i + 1], n = row[i + 1], row[i], n + 1
            assert n == crossings(s, t)
        for r in kinds(4):
            assert wedge(wedge(e[s], e[t]), e[r]) == wedge(e[s], wedge(e[t], e[r]))
    assert crossings((2, 4), (1, 3)) == 3 and wedge(e[2, 4], e[1, 3]) == {(1, 2, 3, 4): -1}
    # other edges, the same sheet, the same product
    other = wedge(e[1,], {(3,): 1, (1,): 1})
    assert other == e[1, 3] and wedge(e[2,], other) == wedge(e[2,], e[1, 3])
    # the full parcel for five edges passes every other parcel for free, and no other odd kind does
    full, rest = (1, 2, 3, 4, 5), [s for s in kinds(5) if s != ()]
    free = [s for s in rest if all(wedge(e[s], e[t]) == wedge(e[t], e[s]) for t in rest)]
    assert [s for s in free if len(s) % 2] == [full] and len(free) == 1 + 10 + 5
    # squares
    assert wedge(OMEGA, OMEGA) == {(1, 2, 3, 4): 2}
    a = {(1,): 2, (2,): -1, (4,): 5}
    assert wedge(a, a) == {}
    sheet = wedge(edge((1, 0, 2, 1)), edge((0, 1, 1, 3)))
    assert wedge(sheet, sheet) == {}
    # sizes
    assert [sum(len(s) == k for s in kinds(3)) for k in range(4)] == [1, 3, 3, 1] and [len(kinds(n)) for n in (3, 4, 5)] == [8, 16, 32]
    assert sum(len(s) % 2 == 0 for s in kinds(5)) == 16
    t = table()
    assert sum(x is not None for row in t for x in row) == 27 and sum(x is not None and x[0] < 0 for row in t for x in row) == 5
    mix = {(): 2, (1,): 1, (1, 2): -3}
    assert wedge(mix, edge((0, 0, 1))) == {(3,): 2, (1, 3): 1, (1, 2, 3): -3}
    # one test for independence
    first = wedge(edge(RODS[0]), edge(RODS[1]))
    assert first == {(1, 2): 1, (1, 3): 1, (2, 3): 1} and wedge(first, edge(RODS[2])) == {} and rank(RODS) == 2
    assert tuple(x - y for x, y in zip(*RODS[:2], strict=True)) == RODS[2]
    small = list(product(range(-2, 3), repeat=3))
    label = wedge(edge(U), edge(V))
    assert label == {(1, 2): 1, (1, 3): 3, (2, 3): 6}
    for w in small:
        value = wedge(edge(w), label).get((1, 2, 3), 0)
        assert value == 6 * w[0] - 3 * w[1] + w[2] and (value == 0) == (rank((U, V, w)) == 2)
        assert bool(wedge(edge(U), edge(w))) == (rank((U, w)) == 2)
    assert wedge(edge(OUTSIDE), label) == {(1, 2, 3): 4} and wedge(edge((0, 0, 1)), label) == {(1, 2, 3): 1}
    # question 1
    assert wedge(wedge(edge((1, 0, 0, 1)), e[2,]), e[3,]) == {(1, 2, 3): 1, (2, 3, 4): 1}
    print('A2 12.4: ok')
