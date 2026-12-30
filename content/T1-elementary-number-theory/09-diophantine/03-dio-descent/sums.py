"""The numbers of T1 9.3: near misses of the square door, the almost frame 225, 272, 353, and the three fields."""
from fractions import Fraction as F
from math import isqrt

STAIR = (40, 33, 27, 22, 16, 11, 7, 4, 1)
NEAR = ((2, 3), (5, 7), (12, 17), (29, 41), (70, 99))
FIELDS = ((5, F(3, 2), F(20, 3), F(41, 6)), (6, F(3), F(4), F(5)), (7, F(24, 5), F(35, 12), F(337, 60)))


def square(k):
    return isqrt(k) ** 2 == k


def fold(q, p):
    """The side and the brace of the small door that is left when a door is folded."""
    return p - q, 2 * q - p


if __name__ == '__main__':
    assert len(STAIR) == 9 and list(STAIR) == sorted(STAIR, reverse=True)
    assert [p * p - 2 * q * q for q, p in NEAR] == [1, -1, 1, -1, 1]
    for a, b in zip(NEAR, NEAR[1:], strict=False):
        assert fold(*b) == a
    assert fold(2, 3) == (1, 1) and fold(1, 1) == (0, 1)
    assert all((2 * q - p) ** 2 - 2 * (p - q) ** 2 == 2 * q * q - p * p for q in range(40) for p in range(40))
    assert (297, 210) == (99 * 3, 70 * 3)
    x, y2, z, m, n, r, s = 15, 272, 353, 17, 8, 4, 1
    assert x ** 4 + y2 ** 2 == z * z and x * x == m * m - n * n and y2 == 2 * m * n and z == m * m + n * n
    assert (17 ** 2 - 8 ** 2, 2 * 17 * 8, 17 ** 2 + 8 ** 2) == (225, 272, 353) and 272 == 4 * (4 * 1 * 17)
    assert x * x + n * n == m * m and n == 2 * r * s and m == r * r + s * s
    assert y2 == 4 * r * s * (r * r + s * s) and square(r) and square(s) and not square(m)
    assert not any(square(a ** 4 + b ** 4) for a in range(1, 200) for b in range(1, a + 1))
    for area, a, b, c in FIELDS:
        assert a * a + b * b == c * c and a * b / 2 == area
    print('ok')
