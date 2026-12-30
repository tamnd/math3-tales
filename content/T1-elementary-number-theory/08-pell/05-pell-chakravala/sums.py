"""The numbers of T1 8.5, the wheel with three windows (chakravala)."""
from fractions import Fraction
from math import gcd, isqrt


def turn(d, x, y, k, m):
    """One turn of the wheel with the handle at m."""
    return Fraction(x * m + d * y, abs(k)), Fraction(x + y * m, abs(k)), Fraction(m * m - d, k)


def handle(d, x, y, k):
    """The allowed m > 0 with the least value of |m*m - d|."""
    return min((m for m in range(1, isqrt(d) + abs(k) + 2) if (x + y * m) % k == 0), key=lambda m: (abs(m * m - d), m))


def wheel(d, stop=(1,)):
    """All stops of the wheel as (m, x, y, miss). The start has m = 0."""
    r = isqrt(d)
    x = r + 1 if (r + 1) ** 2 - d < d - r * r else r
    out = [(0, x, 1, x * x - d)]
    while out[-1][3] not in stop:
        _, x, y, k = out[-1]
        m = handle(d, x, y, k)
        new = turn(d, x, y, k, m)
        assert all(v.denominator == 1 for v in new)
        out.append((m, *map(int, new)))
    return out


def tower(d):
    """The floors of the tower up to the least answer as (number, x, y, miss)."""
    r, m, q = isqrt(d), 0, 1
    a, old, now, out = r, (1, 0), (r, 1), []
    while True:
        out.append((a, *now, now[0] ** 2 - d * now[1] ** 2))
        if out[-1][3] == 1:
            return out
        m = a * q - m
        q = (d - m * m) // q
        a = (r + m) // q
        old, now = now, (a * now[0] + old[0], a * now[1] + old[1])


TRIALS = {m: turn(61, 8, 1, 3, m) for m in range(6, 11)}
THIRTEEN = wheel(13)
SIXTY_ONE = wheel(61)
FLOORS = tower(61)
STOPS = {(x, y) for _, x, y, _ in SIXTY_ONE}
SHORT = (1, -1, 2, -2)
COUNTS = {d: (len(tower(d)), len(wheel(d)) - 1, len(wheel(d, SHORT)) - 1) for d in (13, 61, 67, 97, 103)}

if __name__ == '__main__':
    F = Fraction
    assert TRIALS == {6: (F(109, 3), F(14, 3), F(-25, 3)), 7: (39, 5, -4), 8: (F(125, 3), F(16, 3), 1), 9: (F(133, 3), F(17, 3), F(20, 3)), 10: (47, 6, 13)}
    assert F(125, 3) ** 2 - 61 * F(16, 3) ** 2 == 1 and 39**2 - 61 * 25 == -4
    assert turn(61, 8, 1, 3, 1)[2] == -20 and turn(61, 8, 1, 3, 4)[2] == -15
    # a pair with a common factor makes the wheel jam, although the middle window is whole
    assert 16**2 - 61 * 4 == 12 and turn(61, 16, 2, 12, 10) == (F(47, 2), 3, F(13, 4))
    assert THIRTEEN == [(0, 4, 1, 3), (2, 7, 2, -3), (4, 18, 5, -1), (4, 137, 38, -3), (2, 256, 71, 3), (4, 649, 180, 1)]
    assert [k for *_, k in SIXTY_ONE] == [3, -4, -5, 5, 4, -3, -1, -3, 4, 5, -5, -4, 3, 1]
    assert [m for m, *_ in SIXTY_ONE[1:]] == [7, 9, 6, 9, 7, 8, 8, 7, 9, 6, 9, 7, 8]
    assert SIXTY_ONE[6][1:3] == (29718, 3805) and SIXTY_ONE[-1][1:3] == (1766319049, 226153980)
    skipped = [i for i, (_, x, y, _) in enumerate(FLOORS) if (x, y) not in STOPS]
    assert len(FLOORS) == 22 and len(SIXTY_ONE) == 14 and len(skipped) == 8
    assert skipped == [i for i in range(21) if FLOORS[i + 1][0] == 1]
    assert [FLOORS[i][1:3] for i in skipped[:3]] == [(7, 1), (125, 16), (1070, 137)]
    # the numbers of the proof, and thirteen, where the rule of Oliver fails
    assert 49 - 61 == (7 + 8) * (7 - 8) + 3 and 8 * 5 - 1 * 39 == 1
    t13, s13 = tower(13), {w[1:3] for w in THIRTEEN}
    assert [f[0] for f in t13[:6]] == [3, 1, 1, 1, 1, 6] and t13[2][0] == 1 and t13[1][1:3] == (4, 1) and (4, 1) in s13
    x, y = wheel(67)[3][1:3]
    assert (x, y) == (221, 27) and (x * x + 67 * y * y) // 2 == 48842 and x * y == 5967
    assert handle(67, 8, 1, -3) == 7
    for d in range(2, 2000):
        if isqrt(d) ** 2 == d:
            continue
        w = wheel(d)
        assert w[-1][1:3] == tower(d)[-1][1:3] and len(w) <= len(tower(d))
        assert all(gcd(a, b) == 1 and a * a - d * b * b == k for _, a, b, k in w)
        assert all(abs(a * v - b * u) == 1 for (_, a, b, _), (_, u, v, _) in zip(w, w[1:], strict=False))
        assert all(k * k < 4 * d for *_, k in w)
    print('sums of 8.5 agree', COUNTS, [(a, m) for a, *_, m in FLOORS], [w[1:] for w in wheel(103)], wheel(97, SHORT))
