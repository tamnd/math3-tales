"""The numbers of T1 6.1: loads of tiles, the tray for four, and sixteen guests on thirteen chairs."""
from math import isqrt


def floors(n):
    """All (x, y) with x >= y >= 0 and x*x + y*y == n."""
    return [(x, y) for x in range(isqrt(n), -1, -1) if (y := isqrt(n - x * x)) <= x and x * x + y * y == n]


def left_over(n):
    """The fewest tiles that stay on the cart when two square floors are laid."""
    return min(n - x * x - y * y for x in range(isqrt(n) + 1) for y in range(isqrt(n - x * x) + 1))


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def minus_one(p):
    """The smallest a with a*a one less than a multiple of p, or None."""
    return next((a for a in range(1, p) if (a * a + 1) % p == 0), None)


def chairs(p, a):
    """The chair of each guest (x, y), 0 <= x, y <= m, with m*m < p < (m+1)**2."""
    m = isqrt(p)
    return {(x, y): (a * x - y) % p for x in range(m + 1) for y in range(m + 1)}


def shared(p, a):
    seat = chairs(p, a)
    return [(g, h) for g in seat for h in seat if g < h and seat[g] == seat[h]]


LOADS = [5, 7, 10, 11, 13, 15, 17, 20]
ONES = list(range(5, 62, 4))

if __name__ == '__main__':
    assert [floors(n) for n in LOADS] == [[(2, 1)], [], [(3, 1)], [], [(3, 2)], [], [(4, 1)], [(4, 2)]]
    assert [left_over(n) for n in LOADS] == [0, 2, 0, 1, 0, 2, 0, 0]
    assert all(x * x % 4 == x % 2 for x in range(2000)) and 49 == 4 * 12 + 1 and isqrt(1003) == 31
    assert all(not floors(n) for n in range(3, 20000, 4)) and 1003 % 4 == 3 and 1000003 % 4 == 3
    assert [n for n in ONES if not floors(n)] == [21, 33, 57] and [n for n in ONES if prime(n)] == [5, 13, 17, 29, 37, 41, 53, 61]
    assert minus_one(13) == 5 and minus_one(11) is None and minus_one(21) is None
    seat = chairs(13, 5)
    assert len(seat) == 16 and seat[0, 0] == seat[3, 2] == 0 and seat[0, 3] == seat[2, 0] == 10 and seat[0, 1] == 12
    assert len(shared(13, 5)) == 4 and len(set(seat.values())) == 12
    for p in filter(prime, range(5, 2000, 4)):
        assert len(floors(p)) == 1  # one way only
        for (x, y), (u, v) in shared(p, minus_one(p)):
            assert (x - u) ** 2 + (y - v) ** 2 == p
    assert 5 * 5 + 12 * 12 == 13 * 13 and 3 ** 2 - 2 ** 2 == 5 and 2 * 3 * 2 == 12 and 20 * 20 + 21 * 21 == 29 * 29
    assert floors(1000009) == [(1000, 3), (972, 235)] and 293 * 3413 == 1000009
    assert not floors(1002) and 1002 % 4 == 2 and 11 == 9 + 1 + 1
    print('ok')
