"""The numbers of T1 6.5: four floors, the identity of Euler, two rows of guests, and the way down to a prime."""
from math import isqrt


def four(n):
    """All ways a >= b >= c >= d >= 0 with n tiles, the largest a first."""
    return [(a, b, c, d) for a in range(isqrt(n), -1, -1) for b in range(min(a, isqrt(n - a * a)), -1, -1)
            for c in range(min(b, isqrt(n - a * a - b * b)), -1, -1)
            if (d := isqrt(n - a * a - b * b - c * c)) <= c and d * d == n - a * a - b * b - c * c]


def largest_first(n):
    out = []
    while n:
        out.append(isqrt(n))
        n -= out[-1] ** 2
    return out


def euler(s, t):
    (a, b, c, d), (w, x, y, z) = s, t
    return (a * w + b * x + c * y + d * z, a * x - b * w + c * z - d * y, a * y - b * z - c * w + d * x, a * z + b * y - c * x - d * w)


def tiles(s):
    return sum(v * v for v in s)


def guests(p):
    """The two rows: the chair of x and the chair of y."""
    h = range((p + 1) // 2)
    return [x * x % p for x in h], [(-1 - y * y) % p for y in h]


def start(p):
    xs, ys = guests(p)
    return min(((x, y, 1, 0) for x in range(len(xs)) for y in range(len(ys)) if xs[x] == ys[y]), key=tiles)


def down(s, p):
    """One step of the way: from m*p to a smaller multiple of p. It returns the new sides, all positive, the largest first."""
    m = tiles(s) // p
    if m % 2 == 0:
        e, o = [v for v in s if v % 2 == 0], [v for v in s if v % 2]
        a, b, c, d = o + e
        new = (a + b) // 2, (a - b) // 2, (c + d) // 2, (c - d) // 2
    else:
        small = tuple((v + m // 2) % m - m // 2 for v in s)
        big = euler(s, small)
        assert all(v % m == 0 for v in big)
        new = tuple(v // m for v in big)
    assert tiles(new) % p == 0 and 0 < tiles(new) < m * p
    return tuple(sorted(map(abs, new), reverse=True))


def way(s, p):
    out = [s]
    while tiles(out[-1]) > p:
        out.append(down(out[-1], p))
    return out


def r4(n):
    m = isqrt(n)
    r = range(-m, m + 1)
    return sum(a * a + b * b + c * c + d * d == n for a in r for b in r for c in r for d in r)


def jacobi(n):
    return 8 * sum(d for d in range(1, n + 1) if n % d == 0 and d % 4)


WAY67 = [(26, 23, 1, 0), (13, 13, 12, 11), (18, 3, 1, 1), (8, 6, 5, 3), (7, 4, 1, 1)]

if __name__ == '__main__':
    assert all(four(n) for n in range(3000))
    assert [four(n)[0] for n in (7, 15, 23, 28, 1001)] == [(2, 1, 1, 1), (3, 2, 1, 1), (3, 3, 2, 1), (5, 1, 1, 1), (31, 6, 2, 0)]
    assert next(n for n in range(1, 100) if len(largest_first(n)) > 4) == 23 and largest_first(23) == [4, 2, 1, 1, 1]
    assert four(23) == [(3, 3, 2, 1)]
    assert euler((2, 1, 1, 1), (1, 1, 1, 0)) == (4, 0, 2, -1)
    assert guests(7) == ([0, 1, 4, 2], [6, 5, 2, 4]) and way((3, 2, 1, 0), 7) == [(3, 2, 1, 0), (2, 1, 1, 1)]
    assert euler((4, 2, 1, 0), (1, -1, 1, 0)) == (3, -6, 3, 3) and way((4, 2, 1, 0), 7) == [(4, 2, 1, 0), (2, 1, 1, 1)]
    assert way(WAY67[0], 67) == WAY67 and [tiles(s) // 67 for s in WAY67] == [18, 9, 5, 2, 1]
    for p in range(3, 400, 2):
        if all(p % d for d in range(3, p)):
            xs, ys = guests(p)
            assert len(set(xs)) == len(set(ys)) == (p + 1) // 2 and tiles(start(p)) < p * p
            for x in range(len(xs)):
                for y in range(len(ys)):
                    if xs[x] == ys[y]:
                        assert tiles(way((x, y, 1, 0), p)[-1]) == p
    assert all(r4(n) == jacobi(n) for n in range(1, 40)) and [r4(n) for n in (1, 2, 3, 7)] == [8, 24, 32, 64]
    three = {a * a + b * b + c * c for a in range(9) for b in range(9) for c in range(9)}
    assert 3 in three and 21 in three and 63 not in three
    print('ok')
