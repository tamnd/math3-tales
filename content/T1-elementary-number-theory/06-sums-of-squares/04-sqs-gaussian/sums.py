"""The numbers of T1 6.4: addresses a + bi, their product, division, and the primes among them."""


def mul(z, w):
    return z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0]


def norm(z):
    return z[0] ** 2 + z[1] ** 2


def near(n, d):
    """The whole number nearest to n/d."""
    return (2 * n + d) // (2 * d)


def divide(z, w):
    """Quotient and remainder, with the corner of the tilted grid that is nearest to z."""
    n, t = norm(w), mul(z, (w[0], -w[1]))
    k = near(t[0], n), near(t[1], n)
    m = mul(k, w)
    return k, (z[0] - m[0], z[1] - m[1])


def euclid(z, w):
    """All steps of the algorithm of Euclid as (z, quotient, w, remainder)."""
    out = []
    while w != (0, 0):
        k, r = divide(z, w)
        out.append((z, k, w, r))
        z, w = w, r
    return out


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))


def gauss_prime(z):
    a, b = abs(z[0]), abs(z[1])
    return is_prime(a + b) and (a + b) % 4 == 3 if 0 in (a, b) else is_prime(norm(z))


def splits(z):
    """Is z a product of two addresses that are no units?  By trial."""
    n = norm(z)
    m = int(n ** .5) + 1
    return any(1 < norm(w) < n and divide(z, w)[1] == (0, 0) for w in ((a, b) for a in range(-m, m + 1) for b in range(-m, m + 1)) if w != (0, 0))


def root(p):
    """A number a with a*a + 1 a multiple of p."""
    return next(a for a in (pow(c, (p - 1) // 4, p) for c in range(2, p)) if (a * a + 1) % p == 0)


TURNS = [(1, 0), (0, 1), (-1, 0), (0, -1)]

if __name__ == '__main__':
    assert [mul((2, 1), u) for u in TURNS] == [(2, 1), (-1, 2), (-2, -1), (1, -2)]
    assert mul((2, 1), (3, 2)) == (4, 7) and mul((2, 1), (2, -1)) == (5, 0) and mul((1, 2), (1, -2)) == (5, 0)
    assert mul((1, 1), (1, -1)) == (2, 0) and mul((0, -1), (1, 1)) == (1, -1)
    assert mul((0, -1), (2, 1)) == (1, -2) and mul((0, 1), (2, -1)) == (1, 2)
    assert mul((3, 2), (3, -2)) == (13, 0)
    assert divide((5, 3), (2, 1)) == ((3, 0), (-1, 0)) and mul((5, 3), (2, -1)) == (13, 1)
    assert euclid((13, 0), (5, 1)) == [((13, 0), (3, 0), (5, 1), (-2, -3)), ((5, 1), (-1, 1), (-2, -3), (0, 0))]
    for a in range(-12, 13):
        for b in range(-12, 13):
            if norm((a, b)) > 1:
                assert gauss_prime((a, b)) == (not splits((a, b)))
                assert all(2 * norm(divide((x, y), (a, b))[1]) <= norm((a, b)) for x in range(-20, 21, 3) for y in range(-20, 21, 4))
    assert sum(gauss_prime((a, b)) for a in range(-20, 21) for b in range(-20, 21) if norm((a, b)) < 400) == 316
    good = [(mul(x, y)) for x in ((2, 1), (2, -1)) for y in ((3, 2), (3, -2))]
    assert good == [(4, 7), (8, -1), (8, 1), (4, -7)] and len({mul(z, u) for z in good for u in TURNS}) == 16
    assert mul((2, 1), (2, 1)) == (3, 4)
    s = {a * a + 5 * b * b for a in range(-3, 4) for b in range(-3, 4)}
    assert {1, 4, 9, 6} <= s and not {2, 3} & s
    assert divide((3, 0), (2, 1)) == ((1, -1), (0, 1))
    p, a = 1069, 249
    assert is_prime(p) and root(p) == p - a and pow(2, 267, p) == p - a and a * a + 1 == 58 * p
    assert [(k, r) for _, k, _, r in euclid((p, 0), (a, 1))] == [((4, 0), (73, -4)), ((3, 0), (30, 13)), ((2, -1), (0, 0))]
    assert [norm(z) for z in ((p, 0), (a, 1), (73, -4), (30, 13))] == [1142761, 62002, 5345, 1069] and 30 ** 2 + 13 ** 2 == p
    print('ok')
