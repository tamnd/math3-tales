"""The numbers of T1 6.3: products of loads, primes in pairs, and the number of floors of a load."""
from math import isqrt


def floors(n):
    return [(x, y) for x in range(isqrt(n), -1, -1) if (y := isqrt(n - x * x)) <= x and x * x + y * y == n]


def factors(n):
    """The primes of n, each as often as it occurs."""
    out, d = [], 2
    while n > 1:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    return out


def rule(n):
    f = factors(n)
    return all(f.count(q) % 2 == 0 for q in set(f) if q % 4 == 3)


def r2(n):
    """The number of all (x, y) with signs and order."""
    m = isqrt(n)
    return sum(x * x + y * y == n for x in range(-m, m + 1) for y in ({isqrt(n - x * x), -isqrt(n - x * x)}))


def by_divisors(n):
    d = [k for k in range(1, n + 1) if n % k == 0]
    return 4 * (sum(k % 4 == 1 for k in d) - sum(k % 4 == 3 for k in d))


def points(n):
    """All points with whole coordinates and 0 < x*x + y*y <= n."""
    return sum(2 * isqrt(n - x * x) + 1 for x in range(-isqrt(n), isqrt(n) + 1)) - 1


def cart(step, c, d, left=True):
    """Where the cart stops: c turns of the wheel, a quarter turn, d turns."""
    a, b = step
    return (a * c - b * d, b * c + a * d) if left else (a * c + b * d, b * c - a * d)


CRATES = [45, 63, 90, 245, 1001]

if __name__ == '__main__':
    assert cart((2, 1), 3, 2) == (4, 7) and cart((2, 1), 3, 2, False) == (8, -1) and floors(65) == [(8, 1), (7, 4)]
    for a in range(-7, 8):
        for b in range(-7, 8):
            for c in range(-7, 8):
                for d in range(-7, 8):
                    n = (a * a + b * b) * (c * c + d * d)
                    assert (a * c - b * d) ** 2 + (a * d + b * c) ** 2 == n == (a * c + b * d) ** 2 + (a * d - b * c) ** 2
    assert all(rule(n) == bool(floors(n)) for n in range(1, 5000))
    assert [(n, factors(n), floors(n)) for n in CRATES] == [
        (45, [3, 3, 5], [(6, 3)]), (63, [3, 3, 7], []), (90, [2, 3, 3, 5], [(9, 3)]), (245, [5, 7, 7], [(14, 7)]), (1001, [7, 11, 13], [])]
    assert 1001 % 4 == 1 and 5 * 7 ** 3 == 1715 and not floors(1715)
    for q in (3, 7, 11, 19, 23, 31, 43):
        assert [(x, y) for x in range(q) for y in range(q) if (x * x + y * y) % q == 0] == [(0, 0)]
    assert len([1 for x in range(5) for y in range(5) if (x * x + y * y) % 5 == 0]) == 9
    assert all(r2(n) == by_divisors(n) for n in range(1, 1500))
    assert [r2(n) for n in (65, 25, 9, 21, 13)] == [16, 12, 4, 0, 8]
    assert sum(r2(n) == 0 for n in range(1, 101)) == 57 and max(r2(n) for n in range(1, 101)) == 16
    assert [n for n in range(1, 101) if r2(n) == 16] == [65, 85]
    for n in (25, 100, 1000, 10000, 100000, 1000000):
        print(n, points(n), points(n) / n)
    assert points(100) == sum(r2(n) for n in range(1, 101))
    print('ok')
