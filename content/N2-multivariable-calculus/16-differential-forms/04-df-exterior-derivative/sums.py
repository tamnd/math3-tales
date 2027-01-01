"""The numbers of N2 16.4. A polynomial is {(powers of x, y, z): number}, a form is {increasing list of directions: polynomial}."""
from fractions import Fraction as F
from itertools import combinations


def slope(p, i):
    out = {}
    for powers, c in p.items():
        if powers[i]:
            q = list(powers)
            q[i] -= 1
            out[tuple(q)] = out.get(tuple(q), 0) + c * powers[i]
    return out


def sign(p):
    return (-1) ** sum(p[i] > p[j] for i, j in combinations(range(len(p)), 2))


def add(out, key, p, s):
    if len(set(key)) < len(key):
        return
    lot = out.setdefault(tuple(sorted(key)), {})
    for powers, c in p.items():
        lot[powers] = lot.get(powers, 0) + s * sign(key) * c


def tidy(w):
    w = {k: {q: c for q, c in p.items() if c} for k, p in w.items()}
    return {k: p for k, p in w.items() if p}


def d(w):
    """The machine."""
    out = {}
    for key, p in w.items():
        for i in range(3):
            add(out, (i, *key), slope(p, i), 1)
    return tidy(out)


def wedge(a, b):
    out = {}
    for i, p in a.items():
        for j, q in b.items():
            for u, x in p.items():
                for v, y in q.items():
                    add(out, i + j, {tuple(m + n for m, n in zip(u, v, strict=True)): x * y}, 1)
    return tidy(out)


X, Y, Z, ONE = (1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0)
HEIGHT = {(): {(2, 1, 0): 1}}
BED = {(0,): {(0, 2, 0): 1}, (1,): {(1, 1, 0): 3}}
WIND = {(0,): {Z: 1}, (1,): {X: 1}, (2,): {Y: 1}}
STREAM = {(1, 2): {X: 1}, (0, 2): {Y: -1}, (0, 1): {Z: 1}}
CAT = {(0,): {(0, 2, 0): 1}, (1,): {X: 1}}
H = F(1, 10)
ROUND = (1 * H, 3 * (1 + H) * ((1 + H)**2 - 1) / 2, -(1 + H)**2 * H, -F(3) * ((1 + H)**2 - 1) / 2)

if __name__ == '__main__':
    assert d(HEIGHT) == {(0,): {(1, 1, 0): 2}, (1,): {(2, 0, 0): 1}}
    assert d(BED) == {(0, 1): {Y: 1}}
    # dy^dz + dz^dx + dx^dy, and dz^dx = -dx^dz
    assert d(WIND) == {(0, 1): {ONE: 1}, (1, 2): {ONE: 1}, (0, 2): {ONE: -1}}
    assert d(STREAM) == {(0, 1, 2): {ONE: 3}}
    assert all(d(d(w)) == {} for w in (HEIGHT, BED, WIND, STREAM, {(): {(3, 2, 1): 5, (1, 1, 4): 2}}, {(0,): {(1, 2, 3): 1}, (2,): {(2, 2, 0): 7}}))
    # the small square at (1, 1) with the side 0.1
    assert [float(v) for v in ROUND] == [.1, .3465, -.121, -.315] and sum(ROUND) == F(105, 10000) == F(105, 100) * H * H
    assert sum(ROUND) / H**2 == F(105, 100)
    # a smaller square gives a mean nearer to 1
    h = F(1, 100)
    assert (h + 3 * (1 + h) * ((1 + h)**2 - 1) / 2 - (1 + h)**2 * h - F(3) * ((1 + h)**2 - 1) / 2) / h**2 == F(1005, 1000)
    # the cat's form is not closed
    assert d(CAT) == {(0, 1): {ONE: 1, Y: -2}}
    # between the bent path and the straight one: 1/30
    assert F(13, 15) - F(5, 6) == F(1, 30) == F(1, 2) - F(1, 3) - (F(1, 3) - F(1, 5))
    n = 400
    middles = [(i + .5) / n for i in range(n)]
    total = sum((1 - 2 * (x * x + (j + .5) * (x - x * x) / 50)) * (x - x * x) / 50 / n for x in middles for j in range(50))
    assert abs(total - 1 / 30) < 1e-5
    # the product rule with a minus: x dy and z dx
    a, b = {(1,): {X: 1}}, {(0,): {Z: 1}}
    assert wedge(a, b) == {(0, 1): {(1, 0, 1): -1}} and d(wedge(a, b)) == {(0, 1, 2): {X: -1}}
    assert wedge(d(a), b) == {} and wedge(a, d(b)) == {(0, 1, 2): {X: 1}}
    # questions
    assert d({(2,): {(1, 1, 0): 1}, (0,): {Z: 1}}) == {(1, 2): {X: 1}, (0, 2): {Y: 1, ONE: -1}}
    assert d({(0,): {(0, 1, 1): 1}, (1,): {(1, 0, 1): 1}, (2,): {(1, 1, 0): 1}}) == {}
    assert d({(): {(1, 1, 1): 1}}) == {(0,): {(0, 1, 1): 1}, (1,): {(1, 0, 1): 1}, (2,): {(1, 1, 0): 1}}
    print('ok')
