"""Each number of T1 8.4: square and triangular floors, the powers of 3 + root 8, and the rule 6 times the last less the one before."""
from math import isqrt, sqrt

SEED = (3, 1)


def wed(p, q, d=8):
    return p[0] * q[0] + d * p[1] * q[1], p[0] * q[1] + p[1] * q[0]


def powers(p, n):
    out = [(1, 0)]
    for _ in range(n):
        out.append(wed(out[-1], p))
    return out


ALL = powers(SEED, 5)
EVERY_SECOND = powers((17, 6), 2)
FLOORS = [((x - 1) // 2, y, y * y) for x, y in ALL[1:]]  # rows of the triangle, side of the square, tiles
RULER = [x + y * sqrt(8) for x, y in ALL]

if __name__ == '__main__':
    assert sum(range(1, 9)) == 36 == 6 ** 2 and sum(range(1, 50)) == 1225 == 35 ** 2 and 8 * 6 + 1 == 7 ** 2
    assert all(8 * n * (n + 1) // 2 + 1 == (2 * n + 1) ** 2 for n in range(1000))
    assert ALL == [(1, 0), (3, 1), (17, 6), (99, 35), (577, 204), (3363, 1189)]
    assert FLOORS == [(1, 1, 1), (8, 6, 36), (49, 35, 1225), (288, 204, 41616), (1681, 1189, 1413721)]
    # up to a million tiles a search finds the same floors and no other
    found = [m * m for m in range(1, 1000) if isqrt(8 * m * m + 1) ** 2 == 8 * m * m + 1]
    assert found == [1, 36, 1225, 41616]
    assert [round(v, 2) for v in RULER[:5]] == [1, 5.83, 33.97, 197.99, 1154]
    assert EVERY_SECOND == [(1, 0), (17, 6), (577, 204)] and wed((99, 35), (17, -6)) == (3, 1) and wed((99, 35), (3, -1)) == (17, 6)
    for a, b, c in zip(ALL, ALL[1:], ALL[2:], strict=False):
        assert c == (6 * b[0] - a[0], 6 * b[1] - a[1])
    assert 6 * 35 - 6 == 204 and 6 * 204 - 35 == 1189 and 6 * 99 - 17 == 577
    assert abs(sqrt(8) - 577 / 204) < 1e-5 and round(RULER[1] ** 2) == 34
    # the next answer for 61 after the giant has 20 digits
    x, y = 1766319049, 226153980
    assert len(str(2 * x * x - 1)) == 19 and (2 * x * x - 1) ** 2 - 61 * (2 * x * y) ** 2 == 1
    # question 1: seven floors for d = 2 instead; question 3: the seed for 3
    assert powers((2, 1), 0) == [(1, 0)] and wed((2, 1), (2, 1), 3) == (7, 4) and wed((7, 4), (2, 1), 3) == (26, 15) and 4 * 7 - 2 == 26 and 4 * 4 - 1 == 15
    # an answer and its mirror picture
    assert [round(17 + 6 * sqrt(8), 2), round(17 - 6 * sqrt(8), 2), round(12 * sqrt(8), 2)] == [33.97, .03, 33.94] and 1189 ** 2 == 1413721
    print('ok')
