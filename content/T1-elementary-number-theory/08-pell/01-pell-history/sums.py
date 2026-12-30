"""Each number of T1 8.1: small answers of x*x - d*y*y = 1, the misses of 61, and the least answers of the neighbours."""
from math import isqrt, sqrt

SMALL = {2: (3, 2), 3: (2, 1), 5: (9, 4), 6: (5, 2), 7: (8, 3)}
TWO = [(3, 2), (17, 12), (99, 70)]


def is_square(n):
    return n >= 0 and isqrt(n) ** 2 == n


def least(d, limit=100000):
    """The answer with the smallest y > 0, by trying y = 1, 2, 3 and so on."""
    return next(((isqrt(d * y * y + 1), y) for y in range(1, limit) if is_square(d * y * y + 1)), None)


def miss(d, y):
    """The side x whose square is nearest to d*y*y, and the miss x*x - d*y*y."""
    low = isqrt(d * y * y)
    x = min((low, low + 1), key=lambda v: abs(v * v - d * y * y))
    return x, x * x - d * y * y


LEAST = {d: least(d) for d in range(2, 16) if not is_square(d)}
MISSES = [miss(61, y) for y in range(1, 41)]

if __name__ == '__main__':
    for d, (x, y) in SMALL.items():
        assert x * x == d * y * y + 1 and least(d) == (x, y)
    # two squares are never one apart, apart from 0 and 1; the next square needs a border of 2s + 1 tiles
    assert [(s + 1) ** 2 - s * s for s in (6, 30)] == [13, 61]
    assert all(not is_square(s * s + 1) for s in range(1, 10000))
    assert all(least(d, 2000) is None for d in (4, 9, 16))
    assert round(sqrt(62), 2) == 7.87
    # 61 y*y is never a square: the prime 61 stands in it an odd number of times
    assert all(not is_square(61 * y * y) for y in range(1, 10000))
    assert [round((x / y) ** 2, 5) for x, y in TWO] == [2.25, 2.00694, 2.0002]
    assert [round(x / y, 6) for x, y in TWO] == [1.5, 1.416667, 1.414286] and round(sqrt(2), 6) == 1.414214
    assert [round(x / y - sqrt(2), 6) for x, y in TWO] == [0.085786, 0.002453, 0.000072]
    for x, y in TWO:
        assert x * x - 2 * y * y == 1 and abs(x / y - sqrt(2) - 1 / (y * (x + y * sqrt(2)))) < 1e-12
        assert x / y - sqrt(2) < 1 / (2 * sqrt(2) * y * y)
    assert MISSES[:5] == [(8, 3), (16, 12), (23, -20), (31, -15), (39, -4)]
    assert [61 * y * y for y in range(1, 6)] == [61, 244, 549, 976, 1525]
    assert all(m != 1 for _, m in MISSES) and least(61, 1001) is None
    assert min(abs(m) for _, m in MISSES) == 3 and [y for y, (_, m) in enumerate(MISSES, 1) if abs(m) <= 5] == [1, 5, 21] and MISSES[20][1] == -5
    assert least(60) == (31, 4) and least(62) == (63, 8) and 47 * 47 - 61 * 36 == 13
    assert LEAST == {2: (3, 2), 3: (2, 1), 5: (9, 4), 6: (5, 2), 7: (8, 3), 8: (3, 1), 10: (19, 6), 11: (10, 3), 12: (7, 2),
                     13: (649, 180), 14: (15, 4), 15: (4, 1)}
    assert 9 * 20 == 180 and all(least(c * c - 1) == (c, 1) for c in range(2, 60)) and 30 * 30 - 2 * 20 * 20 == 100
    print('ok')
