"""Numbers of A2 12.6: the missing edges, areas with a ruler, the Gram determinant and the star."""
from itertools import combinations, product

U, V = (1, 2, 0), (0, 1, 3)
WRONG = (6, 3, 1)


def crossings(s, t):
    return sum(a > b for a in s for b in t)


def sign(s, n):
    """The sign of the row: first the edges of s, then the missing ones."""
    return (-1) ** crossings(s, rest(s, n))


def rest(s, n):
    return tuple(i for i in range(1, n + 1) if i not in s)


def star(a, n):
    """The missing part of a mixture {kind: number}."""
    return {rest(s, n): sign(s, n) * x for s, x in a.items()}


def wedge(a, b):
    out = {}
    for (s, x), (t, y) in product(a.items(), b.items()):
        if not set(s) & set(t):
            key = tuple(sorted(s + t))
            out[key] = out.get(key, 0) + (-1) ** crossings(s, t) * x * y
    return {k: v for k, v in out.items() if v}


def edge(v):
    return {(i + 1,): x for i, x in enumerate(v) if x}


def sheet(u, v):
    return wedge(edge(u), edge(v))


def label(u, v):
    return tuple(u[i] * v[j] - u[j] * v[i] for i, j in combinations(range(len(u)), 2))


def dot(u, v):
    return sum(x * y for x, y in zip(u, v, strict=True))


def gram(u, v):
    return dot(u, u) * dot(v, v) - dot(u, v) ** 2


def arrow(u, v):
    a = star(sheet(u, v), 3)
    return tuple(a.get((i,), 0) for i in (1, 2, 3))


def kinds(n, k):
    return list(combinations(range(1, n + 1), k))


if __name__ == '__main__':
    # the three places, and the two ends
    assert [(rest(s, 3), sign(s, 3)) for s in kinds(3, 2)] == [((3,), 1), ((2,), -1), ((1,), 1)]
    assert star({(): 1}, 3) == {(1, 2, 3): 1} and star({(1, 2, 3): 1}, 3) == {(): 1}
    # the leaning sheet
    n = arrow(U, V)
    assert label(U, V) == (1, 3, 6) and n == (6, -3, 1) and dot(n, U) == dot(n, V) == 0
    assert dot(WRONG, U) == 12 and dot(WRONG, V) == 6
    # area in three ways
    assert dot(U, U) == 5 and dot(V, V) == 10 and dot(U, V) == 2
    assert gram(U, V) == dot(n, n) == sum(x * x for x in label(U, V)) == 46
    assert 6.78 < 46 ** .5 < 6.79
    small = list(product(range(-2, 3), repeat=3))
    for u, v in product(small, repeat=2):
        m = arrow(u, v)
        assert gram(u, v) == dot(m, m) and dot(m, u) == dot(m, v) == 0
        assert arrow(v, u) == tuple(-x for x in m)
    for u, v in product(list(product((-1, 0, 2), repeat=4)), repeat=2):
        assert gram(u, v) == sum(x * x for x in label(u, v))
    # four edges
    assert [(rest(s, 4), sign(s, 4)) for s in kinds(4, 2)] == [((3, 4), 1), ((2, 4), -1), ((2, 3), 1), ((1, 4), 1), ((1, 3), -1), ((1, 2), 1)]
    omega = {(1, 2): 1, (3, 4): 1}
    assert star(omega, 4) == omega
    assert star(star({(1,): 1}, 4), 4) == {(1,): -1}
    # twice missing, and the rule that defines the star
    for m in range(1, 6):
        for k in range(m + 1):
            for s, t in product(kinds(m, k), repeat=2):
                assert star(star({s: 1}, m), m) == {s: (-1) ** (k * (m - k))}
                assert wedge({s: 1}, star({t: 1}, m)) == ({tuple(range(1, m + 1)): 1} if s == t else {})
    # questions
    p = label((1, 1, 1), (1, 0, -1))
    assert p == (-1, -2, -1) and dot(p, p) == gram((1, 1, 1), (1, 0, -1)) == 6 == 3 * 2 - 0
    assert star({(1,): 1}, 4) == {(2, 3, 4): 1} and star({(2, 4): 1}, 4) == {(1, 3): -1}
    print('A2 12.6: ok')
