"""The numbers of T1 9.5: y^2 = x^3 - 2, the numbers a + b*sqrt(-d), y^2 = x^3 + 7, the search for k = 17, and the powers 8 and 9."""
from math import gcd, isqrt


def square(n):
    return n >= 0 and isqrt(n) ** 2 == n


def nearest(n):
    """The square that is nearest to n, as its root."""
    r = isqrt(n)
    return r if n - r * r <= (r + 1) ** 2 - n else r + 1


CUBES = {x: (x ** 3 - 2, nearest(x ** 3 - 2)) for x in range(2, 9)}


def times(u, v, d=2):
    """The product of a + b*sqrt(-d) and c + e*sqrt(-d)."""
    return u[0] * v[0] - d * u[1] * v[1], u[0] * v[1] + u[1] * v[0]


def cube(u, d=2):
    return times(times(u, u, d), u, d)


def norm(u, d=2):
    return u[0] ** 2 + d * u[1] ** 2


def second(a, b, d=2):
    """The second part of (a + b*sqrt(-d))^3."""
    return b * (3 * a * a - d * b * b)


def search(k, bound):
    return [(x, isqrt(x ** 3 + k)) for x in range(-bound, bound + 1) if square(x ** 3 + k)]


SEVENTEEN = search(17, 6000)
SQUARES64 = sorted({n * n % 64 for n in range(64)})


def seven(x):
    """x^3 + 7, and the two factors of x^3 + 8."""
    return x ** 3 + 7, x + 2, x * x - 2 * x + 4


def primes(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out


POWERS = sorted({b ** e for b in range(1, 13) for e in range(2, 9) if b ** e <= 150})

if __name__ == '__main__':
    assert 25 + 2 == 27 == 3 ** 3 and 5 * 5 == 25
    assert {x: v[0] for x, v in CUBES.items()} == {2: 6, 3: 25, 4: 62, 5: 123, 6: 214, 7: 341, 8: 510}
    assert {x: v[0] - v[1] ** 2 for x, v in CUBES.items()} == {2: 2, 3: 0, 4: -2, 5: 2, 6: -11, 7: 17, 8: -19}
    assert [CUBES[x][1] for x in range(2, 9)] == [2, 5, 8, 11, 15, 18, 23]
    assert search(-2, 10000) == [(3, 5)]
    assert 10 ** 3 - 2 == 998 and 1001 ** 2 - 1000 ** 2 == 2001
    assert SEVENTEEN == [(-2, 3), (-1, 4), (2, 5), (4, 9), (8, 23), (43, 282), (52, 375), (5234, 378661)]
    assert 5234 ** 3 + 17 == 378661 ** 2
    assert len(SQUARES64) == 12
    share = 1
    for m in (64, 63, 65, 11):
        share *= len({n * n % m for n in range(m)}) / m
    assert 1 / 121 < share < 1 / 119
    # the new numbers
    assert times((1, 1), (1, 1)) == (-1, 2) and cube((1, 1)) == (-5, 1) and cube((-1, 1)) == (5, 1)
    assert times((5, 1), (5, -1)) == (27, 0)
    assert norm((1, 1)) == 3 and norm((-1, 2)) == 9 and norm((5, 1)) == 27
    small = range(-7, 8)
    for d in (2, 26):
        for a in small:
            for b in small:
                assert cube((a, b), d) == (a ** 3 - 3 * d * a * b * b, second(a, b, d))
                assert norm(times((a, b), (3, -2), d), d) == norm((a, b), d) * norm((3, -2), d)
    assert 216 == 8 * 27 and gcd(8, 27) == 1 and 4 * 2 == 2 ** 3
    big = range(-60, 61)
    assert [(a, b) for a in big for b in big if second(a, b) == 1] == [(-1, 1), (1, 1)]
    # y odd, and the common divisor
    assert all((y * y + 2) % 4 == 2 for y in range(0, 100, 2))
    assert norm((0, 2)) == 8
    # the bad numbers with 26
    assert times((1, 1), (1, -1), 26) == (27, 0) and norm((1, 1), 26) == 27 and norm((3, 0), 26) == 9
    assert not [(a, b) for a in range(-3, 4) for b in range(-1, 2) if norm((a, b), 26) == 3]
    assert [(a, b) for a in range(-3, 4) for b in range(-1, 2) if norm((a, b), 26) == 9] == [(-3, 0), (3, 0)]
    assert [(a, b) for a in big for b in big if second(a, b, 26) == 1] == [(-3, 1), (3, 1)]
    assert cube((-3, 1), 26) == (207, 1) and 207 ** 2 + 26 == 42875 == 35 ** 3 and 1 + 26 == 27
    assert .5 ** 2 + 2 * .5 ** 2 == .75 and .5 ** 2 + 26 * .5 ** 2 == 6.75
    # seven more
    assert [x ** 3 + 7 for x in range(1, 6)] == [8, 15, 34, 71, 132]
    assert {n * n % 8 for n in range(8)} == {0, 1, 4}
    assert [seven(x) for x in (3, 5, 7, 9)] == [(34, 5, 7), (132, 7, 19), (350, 9, 39), (736, 11, 67)] and 39 == 3 * 13
    for x in range(-1, 400, 2):
        n, one, two = seven(x)
        assert n + 1 == one * two and two == (x - 1) ** 2 + 3 and two % 4 == 3
        assert any(p % 4 == 3 for p in primes(two))
    for p in (3, 7, 11, 19, 23, 31, 43, 47, 67):
        assert (p - 1) not in {n * n % p for n in range(p)}
    assert search(7, 10000) == []
    assert (2 ** 3 + 7 - 2 ** 2) % 11 == 0 and 2 ** 3 + 7 == 15
    assert (2 ** 256 - 2 ** 32 - 977) % 4 == 3 and len(str(2 ** 256 - 2 ** 32 - 977)) == 78
    # powers
    assert POWERS == [1, 4, 8, 9, 16, 25, 27, 32, 36, 49, 64, 81, 100, 121, 125, 128, 144]
    assert [(p, q) for p, q in zip(POWERS, POWERS[1:], strict=False) if q == p + 1] == [(8, 9)]
    print('9.5 ok')
