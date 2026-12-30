"""Each number of T1 8.3: the towers (continued fractions) of the roots of 7, 13 and 61, their pairs and their misses."""
from math import isqrt, sqrt


def tower(d, floors):
    """For each floor: (P, Q, a) with the number (root d + P)/Q on it and its whole part a, and the pair (x, y) so far."""
    root, p, q, out = isqrt(d), 0, 1, []
    (x0, y0), (x, y) = (0, 1), (1, 0)
    for _ in range(floors):
        a = (root + p) // q
        (x0, y0), (x, y) = (x, y), (a * x + x0, a * y + y0)
        out.append(((p, q, a), (x, y)))
        p = a * q - p
        q = (d - p * p) // q
    return out


def period(d):
    row = [q for (_, q, _), _ in tower(d, 400)]
    return row.index(1, 1)


def misses(d, floors):
    return [x * x - d * y * y for _, (x, y) in tower(d, floors)]


def least(d):
    k = period(d)
    n = k if k % 2 == 0 else 2 * k
    return n, tower(d, n)[-1][1]


GAPS7 = [1.0] + [abs(x - y * sqrt(7)) for _, (x, y) in tower(7, 4)]
MISS7, MISS13, MISS61 = misses(7, 8), misses(13, 10), misses(61, 22)

if __name__ == '__main__':
    t = tower(7, 5)
    assert [f for f, _ in t] == [(0, 1, 2), (2, 3, 1), (1, 2, 1), (1, 3, 1), (2, 1, 4)]
    assert [p for _, p in t] == [(2, 1), (3, 1), (5, 2), (8, 3), (37, 14)] and MISS7 == [-3, 2, -3, 1] * 2
    assert [round((sqrt(7) + p) / q, 3) for (p, q, _), _ in t] == [2.646, 1.549, 1.823, 1.215, 4.646]
    assert [round(g, 3) for g in GAPS7] == [1, .646, .354, .292, .063]
    assert (3 * 1 + 2, 1 + 1) == (5, 2) and (5 + 3, 2 + 1) == (8, 3) and (4 * 8 + 5, 4 * 3 + 2) == (37, 14)
    assert [round(g, 4) for g in GAPS7[2:]] == [.3542, .2915, .0627]
    # the number on a floor says how often the new gap fits into the gap before it, and its denominator is the last miss
    for d in (7, 13, 61, 62, 109):
        rows = tower(d, 6)
        gaps = [1.0] + [abs(x - y * sqrt(d)) for _, (x, y) in rows]
        for n in range(1, 6):
            (p, q, _), _ = rows[n]
            assert abs((sqrt(d) + p) / q - gaps[n - 1] / gaps[n]) < 1e-4
            assert q == abs(misses(d, 6)[n - 1])
    assert 28 - 25 == 3 and 15 - 14 == 1
    assert [a for (_, _, a), _ in tower(13, 6)] == [3, 1, 1, 1, 1, 6]
    assert [p for _, p in tower(13, 10)] == [(3, 1), (4, 1), (7, 2), (11, 3), (18, 5), (119, 33), (137, 38), (256, 71), (393, 109), (649, 180)]
    assert MISS13 == [-4, 3, -3, 4, -1, 4, -3, 3, -4, 1] and (324 + 325, 90 + 90) == (649, 180)
    assert [a for (_, _, a), _ in tower(61, 12)] == [7, 1, 4, 3, 1, 2, 2, 1, 3, 4, 1, 14]
    assert MISS61[:11] == [-12, 3, -4, 9, -5, 5, -9, 4, -3, 12, -1] and MISS61[-1] == 1
    assert tower(61, 11)[-1][1] == (29718, 3805) and tower(61, 22)[-1][1] == (1766319049, 226153980)
    assert 1766319049 ** 2 - 61 * 226153980 ** 2 == 1
    assert {d: (period(d), *least(d)) for d in (7, 13, 60, 61, 62)} == {
        7: (4, 4, (8, 3)), 13: (5, 10, (649, 180)), 60: (4, 4, (31, 4)), 61: (11, 22, (1766319049, 226153980)), 62: (4, 4, (63, 8))}
    # below 200 each d that is not a square has an answer; the text gives the reason for all
    assert all(least(d)[1][0] ** 2 - d * least(d)[1][1] ** 2 == 1 for d in range(2, 200) if isqrt(d) ** 2 != d)
    assert least(109)[1][0] == 158070671986249 and period(3) == 2 and least(3)[1] == (2, 1)
    assert period(17) == 1 and tower(17, 2)[0][1] == (4, 1) and least(17)[1] == (33, 8)
    # the field in kilometres; the sun is about 1,391,000 km wide, the moon is about 384,000 km away
    assert 1766319049 // 1000 == 1766319 and round(226153980 / 1000) == 226154 and 1766319 > 1391000 and 226154 > 384000 / 2
    print('ok')
