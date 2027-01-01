"""The numbers of P1 7.5: five days of wind, the small kites again, a drift with its distance, and clouds."""
import random
from fractions import Fraction as Q
from math import sqrt

DAYS = [(1, 3), (2, 6), (3, 2), (4, 5), (5, 9)]     # wind in metres per second, height in tens of metres
DRIFT = [(-1, 1), (0, 0), (1, 1)]                   # drift X and distance from the middle Y


def mean(v):
    v = list(v)
    return sum(v, Q(0)) / len(v)


def cov(pairs):
    a, b = mean(x for x, _ in pairs), mean(y for _, y in pairs)
    return mean((x - a) * (y - b) for x, y in pairs)


def var(v):
    return cov([(x, x) for x in v])


def rho(pairs):
    return float(cov(pairs)) / sqrt(var(x for x, _ in pairs) * var(y for _, y in pairs)) if cov(pairs) else 0.0


def cloud(r, n, seed):
    """n points whose correlation is made to be exactly r (mean 0 and variance 1 for both numbers)."""
    g = random.Random(seed)
    x, z = [g.gauss(0, 1) for _ in range(n)], [g.gauss(0, 1) for _ in range(n)]

    def tidy(v):
        m = sum(v) / n
        s = sqrt(sum((a - m) ** 2 for a in v) / n)
        return [(a - m) / s for a in v]
    x = tidy(x)
    k = sum(a * b for a, b in zip(x, z, strict=True)) / n
    z = tidy([b - k * a for a, b in zip(x, z, strict=True)])
    return [(a, r * a + sqrt(1 - r * r) * b) for a, b in zip(x, z, strict=True)]


if __name__ == '__main__':
    assert mean(x for x, _ in DAYS) == 3 and mean(y for _, y in DAYS) == 5
    assert [(x - 3) * (y - 5) for x, y in DAYS] == [4, -1, 0, 0, 8] and cov(DAYS) == Q(11, 5)
    assert mean(x * y for x, y in DAYS) == Q(86, 5) and Q(86, 5) - 15 == Q(22, 10)
    assert var(x for x, _ in DAYS) == 2 and var(y for _, y in DAYS) == 6 and round(rho(DAYS), 2) == .64
    assert cov([(x, 10 * y) for x, y in DAYS]) == 22 and abs(rho([(x, 10 * y) for x, y in DAYS]) - rho(DAYS)) < 1e-12
    assert abs(rho([(x, Q(x, 10)) for x, _ in DAYS]) - 1) < 1e-12
    # the smallest mean square: Var Y - Cov^2 / Var X
    t = Q(11, 10)
    assert mean((t * (x - 3) - (y - 5)) ** 2 for x, y in DAYS) == 6 - Q(11, 5) ** 2 / 2 == Q(358, 100)
    assert var(x + y for x, y in DAYS) == 2 + 6 + 2 * Q(11, 5)
    # flat pulls, by integrals of x^2: 1/3 - 1/4
    flat = Q(1, 3) - Q(1, 4)
    assert flat == Q(1, 12) and 2 * flat + 2 * flat == Q(4, 12) and 2 * flat - 2 * flat == 0
    r, n = random.Random(75), 200_000
    pairs = [(r.random(), r.random()) for _ in range(n)]
    s = [a + b for a, b in pairs]
    m = sum(s) / n
    assert abs(sum((v - m) ** 2 for v in s) / n - 1 / 6) < .002
    # the summit
    assert mean(x for x, _ in DRIFT) == 0 and mean(y for _, y in DRIFT) == Q(2, 3) and cov(DRIFT) == 0
    assert Q(1, 3) != Q(1, 3) * Q(1, 3)
    assert [x * (y - Q(2, 3)) for x, y in DRIFT] == [Q(-1, 3), 0, Q(1, 3)]
    # two dice: sum and difference
    dice = [(a + b, a - b) for a in range(1, 7) for b in range(1, 7)]
    assert cov(dice) == 0 and (12, 1) not in dice
    # a string of ten metres cut in two, and the third question
    assert abs(rho([(x, 10 - x) for x in range(11)]) + 1) < 1e-12
    for q in (.9, 0, -.6):
        c = cloud(q, 120, 5)
        assert abs(sum(a * b for a, b in c) / 120 - q) < 1e-9
    print('ok')
