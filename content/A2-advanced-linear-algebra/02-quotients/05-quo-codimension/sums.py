"""The sums of A2 2.5: three locks, three keys, remainders, and x squared as minus one."""
from fractions import Fraction as Q
from itertools import product

# A recipe is a list of numbers, the constant term first.
M = [-6, 11, -6, 1]                                                # (x-1)(x-2)(x-3)
KEYS = [[Q(3), Q(-5, 2), Q(1, 2)], [Q(-3), Q(4), Q(-1)], [Q(1), Q(-3, 2), Q(1, 2)]]
CUBE, TWIN = [0, 0, 0, 1], [6, -11, 6]
I = [1, 0, 1]                                                      # x^2 + 1


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def add(p, q, c=1):
    n = max(len(p), len(q))
    p, q = list(p) + [0] * (n - len(p)), list(q) + [0] * (n - len(q))
    return trim([a + c * b for a, b in zip(p, q, strict=True)])


def mul(p, q):
    r = [0] * (len(p) + len(q))
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def at(p, x):
    return sum(a * x ** i for i, a in enumerate(p))


def divide(p, m):
    """(g, r) with p = g m + r and the degree of r below that of m; the top number of m is 1."""
    r, g = trim(p), []
    while len(r) >= len(m):
        t = [0] * (len(r) - len(m)) + [r[-1]]
        g, r = add(g, t), add(r, mul(t, m), -1)
    return g, r


def readings(p):
    return tuple(at(p, x) for x in (1, 2, 3))


def rank(rows):
    m, r = [[Q(x) for x in row] for row in rows], 0
    for c in range(len(m[0])):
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


def missing(locks, n):
    """The number of independent locks on the recipes 1, x, ..., x^(n-1)."""
    return rank([[f([0] * i + [1]) for i in range(n)] for f in locks])


if __name__ == '__main__':
    assert mul(mul([-1, 1], [-2, 1]), [-3, 1]) == M and readings(M) == (0, 0, 0)
    assert [readings(k) for k in KEYS] == [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    assert KEYS[0] == [c / Q(2) for c in mul([-2, 1], [-3, 1])] and KEYS[1] == [-c for c in mul([-1, 1], [-3, 1])]
    assert KEYS[2] == [c / Q(2) for c in mul([-1, 1], [-2, 1])]
    assert readings(CUBE) == readings(TWIN) == (1, 8, 27)
    mix = []
    for c, k in zip(readings(CUBE), KEYS, strict=True):
        mix = add(mix, k, c)
    assert mix == TWIN and add(CUBE, TWIN, -1) == M
    # endless, less endless: 0, 3, or endless again (counted on the first n shelves)
    for n in (10, 20, 40):
        assert n - len(range(3, n)) == 3 and n - len(range(0, n, 2)) == n // 2
    locks = [lambda p, x=x: at(p, x) for x in (1, 2, 3)]
    for n in (3, 4, 8, 12):
        assert [missing(locks[:k], n) for k in (1, 2, 3)] == [1, 2, 3]
        assert missing(locks + [lambda p: at(p, 1) + at(p, 2)], n) == 3
    assert missing(locks + [lambda p: at(p, 4)], 8) == 4
    # remainders
    assert divide(CUBE, M) == ([1], TWIN)
    assert divide([0, 0, 0, 0, 1], M) == ([6, 1], [36, -60, 25]) and readings([36, -60, 25]) == (1, 16, 81)
    first = add([0, 0, 0, 0, 1], mul([0, 1], M), -1)        # x^4 less x m, then less 6 m
    assert mul([0, 1], M) == [0, -6, 11, -6, 1] and first == [0, 6, -11, 6]
    assert mul([6], M) == [-36, 66, -36, 6] and add(first, mul([6], M), -1) == [36, -60, 25]
    for p in product(range(-2, 3), repeat=5):       # a recipe passes exactly when its remainder is 0
        g, r = divide(p, M)
        assert add(mul(g, M), r) == trim(p) and readings(r) == readings(p) and (r == []) == (readings(p) == (0, 0, 0))
    # x^2 + 1
    assert [divide([0] * n + [1], I)[1] for n in range(5)] == [[1], [0, 1], [-1], [0, -1], [1]]
    assert mul([1, 1], [1, 1]) == [1, 2, 1] and divide([1, 2, 1], I)[1] == [0, 2]
    for a, b, c, d in product(range(-3, 4), repeat=4):   # the product of the names is the product of complex numbers
        r = divide(mul([a, b], [c, d]), I)[1] + [0, 0]
        z = complex(a, b) * complex(c, d)
        assert (r[0], r[1]) == (z.real, z.imag)
        assert divide(mul(add([a, b], mul([c, 1], I)), [c, d]), I)[1] == trim(r)     # another member of the coset
    # questions
    assert divide([1, 1, 0, 0, 1], I)[1] == [2, 1]
    assert missing([lambda p: at(p, 0), lambda p: p[1] if len(p) > 1 else 0], 9) == 2
    assert missing([lambda p: at(p, 1) - at(p, 2), lambda p: at(p, 2) - at(p, 3), lambda p: at(p, 1) - at(p, 3)], 9) == 2
    print('ok')
