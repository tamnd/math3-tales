"""The numbers of the workshop of T1 Chapter 8."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, sqrt

START = {13: (4, 1, 3), 61: (8, 1, 3)}
TOP = 20  # the last number on the handle of the play
FIRST = [2, 4, 4, 2, 4]
OTHER = [5, 3, 3, 5, 4]
LONG = [7, 9, 6, 9, 7, 8, 8, 7, 9, 6, 9, 7, 8]


def turn(d, s, m):
    """One turn of the wheel, or None if it jams."""
    x, y, k = s
    if (x + y * m) % abs(k):
        return None
    return (x * m + d * y) // abs(k), (x + y * m) // abs(k), (m * m - d) // k


def way(d, handles):
    s, out = START[d], []
    for m in handles:
        s = turn(d, s, m)
        out.append(s)
    return out


def best(d, s):
    good = [m for m in range(1, 400) if (s[0] + s[1] * m) % abs(s[2]) == 0]
    return min(good, key=lambda m: abs(m * m - d))


if __name__ == '__main__':
    for d, handles in ((13, FIRST), (61, LONG)):
        s = START[d]
        for m in handles:
            assert best(d, s) == m
            s = turn(d, s, m)
        assert s[2] == 1
    assert way(13, FIRST) == [(7, 2, -3), (18, 5, -1), (137, 38, -3), (256, 71, 3), (649, 180, 1)]
    assert way(13, OTHER) == [(11, 3, 4), (18, 5, -1), (119, 33, 4), (256, 71, 3), (649, 180, 1)]
    assert way(61, LONG)[-1] == (1766319049, 226153980, 1)
    # no way with the handle from 1 to 20 needs fewer than five turns for 13, or thirteen for 61
    for d, most in ((13, 5), (61, 13)):
        level = {START[d]}
        for n in range(1, most + 1):
            level = {t for s in level for m in range(1, TOP + 1) if (t := turn(d, s, m))}
            assert any(t[2] == 1 for t in level) == (n == most)
    # beans: two squares of 5 by 5 in the corners of a square of 7 by 7
    boxes = {(i, j): (i < 5 and j < 5) + (i > 1 and j > 1) for i, j in product(range(7), repeat=2)}
    count = [sum(v == k for v in boxes.values()) for k in range(3)]
    assert count == [8, 32, 9] and 2 * 25 - 49 == 9 - 8 == 1
    for x, y in ((3, 2), (7, 5), (17, 12), (41, 29), (99, 70)):
        assert (2 * y - x) ** 2 - 2 * (x - y) ** 2 == -(x * x - 2 * y * y)
    # the wheel never makes a common factor, and it jams at 4 on the first turn
    assert turn(13, START[13], 4) is None and turn(13, START[13], 5) == (11, 3, 4)
    assert all(gcd(s[0], s[1]) == 1 for hs in (FIRST, OTHER) for s in way(13, hs))
    # paper
    assert F(297, 210) == F(99, 70) and 99**2 == 9801 == 2 * 70**2 + 1
    assert round(210 * sqrt(2), 3) == 296.985 and round(297 - 210 * sqrt(2), 3) == 0.015
    assert F(210, 1) / F(297, 2) == F(140, 99) and 99 * 99 - 70 * 140 == 1
    # puzzles
    for c in (3, 5, 6):
        d, x, y = c * c + 1, 2 * c * c + 1, 2 * c
        assert x * x - d * y * y == 1 and not any(isqrt(d * v * v + 1) ** 2 == d * v * v + 1 for v in range(1, y))
    assert [(2 * c * c + 1, 2 * c) for c in (3, 5, 6)] == [(19, 6), (51, 10), (73, 12)]
    assert 97**2 - 12 * 28**2 == 1 == 1351**2 - 12 * 390**2 and (14 * 97 - 7, 14 * 28 - 2) == (1351, 390)
    houses = [(n, m) for m in range(2, 300) for n in range(1, m) if n * (n - 1) == m * (m + 1) - n * (n + 1)]
    assert houses == [(6, 8), (35, 49), (204, 288)]
    legs = [(a, a + 1, isqrt(a * a + (a + 1) ** 2)) for a in range(1, 200) if isqrt(a * a + (a + 1) ** 2) ** 2 == a * a + (a + 1) ** 2]
    assert legs == [(3, 4, 5), (20, 21, 29), (119, 120, 169)]
    assert [(2 * a + 1, c) for a, _, c in legs] == [(7, 5), (41, 29), (239, 169)] and 239**2 - 2 * 169**2 == -1
    assert round(1 / (99 / 70 - sqrt(2))) == 13860 and 70 * 198 == 13860
    x, y = 1766319049, 226153980
    assert 1.2e-18 < 1 / (y * (x + y * sqrt(61))) < 1.3e-18
    herds = [(w, b, z) for z in range(1, 6) for w in range(1, 40) for b in range(1, 40) if (w, b) == (F(b, 2) + z, F(w, 3) + z)]
    assert herds == [(9, 8, 5)] and 17 * 22 == 374
    assert {v * v % 5 for v in range(5)} == {0, 1, 4}
    assert 45**2 - 7 * 17**2 == 2 == 9 - 7 and (45 * 3 - 7 * 17, 45 - 17 * 3) == (16, -6) and 64 - 63 == 1
    assert not any(a * a + b * b == 3 * c * c for a, b, c in product(range(1, 41), repeat=3))
    assert all(gcd(s[0], s[1]) == 1 for s in way(61, LONG))
    print('sums of the workshop agree')
