"""The numbers of T1 7.3: towers without a lowest floor, for the root of 2, the golden number and pi."""
from fractions import Fraction as F
from math import isqrt, pi, sqrt

ROOT, GOLD = sqrt(2), (1 + sqrt(5)) / 2


def convergents(floors):
    p, q, p1, q1, out = 1, 0, 0, 1, []
    for a in floors:
        p, p1, q, q1 = a * p + p1, p, a * q + q1, q
        out.append((p, q))
    return out


WHEELS = convergents([1, 2, 2, 2, 2, 2])          # the tile
RACE = {'gold': convergents([1] * 5), 'root': convergents([1, 2, 2, 2, 2]), 'pi': convergents([3, 7, 15, 1, 292])}
LIST = convergents(range(6))                      # Oliver's own list 0, 1, 2, 3, 4, 5

if __name__ == '__main__':
    assert WHEELS == [(1, 1), (3, 2), (7, 5), (17, 12), (41, 29), (99, 70)]
    assert [round(p / q, 5) for p, q in WHEELS] == [1, 1.5, 1.4, 1.41667, 1.41379, 1.41429]
    assert [round(abs(ROOT - p / q), 5) for p, q in WHEELS] == [.41421, .08579, .01421, .00245, .00042, .00007]
    # the bit comes back: 1 / (sqrt 2 - 1) = sqrt 2 + 1, whole part 2
    assert abs((ROOT - 1) * (ROOT + 1) - 1) < 1e-12 and int(ROOT + 1) == 2
    # the squares p^2 and 2 q^2 differ by one, in turn, for the first 40 convergents
    for n, (p, q) in enumerate(convergents([1] + [2] * 39)):
        assert p * p - 2 * q * q == (-1) ** (n + 1)
        assert (p + 2 * q) ** 2 - 2 * (p + q) ** 2 == -(p * p - 2 * q * q)
        if n < 39:
            assert convergents([1] + [2] * 39)[n + 1] == (p + 2 * q, p + q)
    assert [(p * p, 2 * q * q) for p, q in WHEELS[:5]] == [(1, 2), (9, 8), (49, 50), (289, 288), (1681, 1682)]
    # bounds for 41/29
    e = abs(ROOT - 41 / 29)
    assert 29 * 70 == 2030 and 29 * 99 == 2871 and 1 / 2871 < e < 1 / 2030 and round(1 / e) == 2378
    # one metre of side: what the diagonal misses, in millimetres
    assert round(1000 * abs(ROOT - 17 / 12), 1) == 2.5 and round(1000 * e, 1) == .4 and round(1000 * abs(ROOT - 99 / 70), 2) == .07
    # Oliver's list
    assert LIST == [(0, 1), (1, 1), (2, 3), (7, 10), (30, 43), (157, 225)]
    assert [round(p / q, 4) for p, q in LIST] == [0, 1, .6667, .7, .6977, .6978]
    assert 43 * 225 == 9675 and F(157, 225) - F(30, 43) == F(1, 9675)
    deep = convergents(range(20))[-1]
    assert deep[0] * 10 ** 5 // deep[1] == 69777
    x = F(*deep)
    for a in range(8):                             # measuring gives the list back
        assert x.numerator // x.denominator == a
        x = 1 / (x - a)
    # the race
    assert [q for _, q in RACE['gold']] == [1, 1, 2, 3, 5] and [q for _, q in RACE['root']] == [1, 2, 5, 12, 29]
    assert [q for _, q in RACE['pi']] == [1, 7, 106, 113, 33102] and RACE['pi'][-1] == (103993, 33102)
    assert RACE['gold'][-1] == (8, 5) and round(abs(GOLD - 1.6), 3) == .018
    assert abs(pi - 103993 / 33102) < 1e-9 and abs(GOLD * GOLD - GOLD - 1) < 1e-12 and round(GOLD, 3) == 1.618
    # general: signs, gaps and Fibonacci growth for the roots of all numbers up to 60 that are no squares
    fib = [1, 1]
    while len(fib) < 30:
        fib.append(fib[-1] + fib[-2])
    for d in range(2, 61):
        r = isqrt(d)
        if r * r == d:
            continue
        P, Q, a, floors = 0, 1, r, [r]
        while len(floors) < 25:
            P = a * Q - P
            Q = (d - P * P) // Q
            a = (P + r) // Q
            floors.append(a)
        c = convergents(floors)
        for n in range(24):
            (p, q), (p2, q2) = c[n], c[n + 1]
            assert (p * p < d * q * q) == (n % 2 == 0) and q >= fib[n]
            t = 1 if n % 2 == 0 else -1            # |sqrt d - p/q| < 1/(q q2)
            assert F(p, q) + F(t, q * q2) == F(p2, q2)
    # think about it
    assert abs(1 / ROOT - .70710678) < 1e-8 and convergents([0, 1, 2, 2]) == [(0, 1), (1, 1), (2, 3), (5, 7)]
    assert abs(ROOT / 2 - 1 / (1 + 1 / (1 + ROOT))) < 1e-12
    y = 1 + sqrt(2)
    assert abs(y - (2 + 1 / y)) < 1e-12 and abs((3 + sqrt(13)) / 2 - (3 + 2 / (3 + sqrt(13)))) < 1e-12
    print('ok')
