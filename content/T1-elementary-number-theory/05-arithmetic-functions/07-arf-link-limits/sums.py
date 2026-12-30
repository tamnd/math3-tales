"""The numbers of T1 5.7: the visitors of day 5040, the ratio and the difference of mean and logarithm, Euler's constant, the fence, the orchard."""
from math import e, factorial, gcd, isqrt, log, pi, sqrt

GAMMA = 0.5772156649015329
DAYS = range(5035, 5043)


def sieve(limit):
    """Visitor k comes on each k-th day; the list says how many come on each day."""
    visitors = [0] * (limit + 1)
    for k in range(1, limit + 1):
        for day in range(k, limit + 1, k):
            visitors[day] += 1
    return visitors


def folded(x):
    s = isqrt(x)
    return 2 * sum(x // d for d in range(1, s + 1)) - s * s


def harmonic(x):
    return sum(1 / n for n in range(1, x + 1))


def phis(limit):
    out = list(range(limit + 1))
    for p in range(2, limit + 1):
        if out[p] == p:
            for n in range(p, limit + 1, p):
                out[n] -= out[n] // p
    return out


def fence(limit):
    """The error of the smooth formula x log x + (2 gamma - 1) x at each whole number x."""
    out, run = [0.0], 0
    for x in range(1, limit + 1):
        run += VISITORS[x]
        out.append(run - x * log(x) - (2 * GAMMA - 1) * x)
    return out


VISITORS = sieve(100000)
UP_TO = VISITORS[1:5041]
RATIOS = {x: folded(x) / x for x in (10, 100, 1000, 10000, 1000000, 10 ** 9)}

if __name__ == '__main__':
    assert [VISITORS[d] for d in DAYS] == [8, 6, 8, 8, 2, 60, 3, 4] and 71 * 71 == 5041 and 5040 == factorial(7) and max(UP_TO) == 60
    assert round(sum(UP_TO[:5038]) / 5038, 1) == 8.7 == round(sum(UP_TO) / 5040, 1) and round(log(5040), 1) == 8.5 and folded(5040) == sum(UP_TO)
    assert sum(v > 25 for v in UP_TO) == 142
    assert sum(v < sum(UP_TO) / 5040 for v in UP_TO) == 3518 and round(3518 / 50.4) == 70
    assert [round(m / log(x), 3) for x, m in RATIOS.items()] == [1.173, 1.047, 1.023, 1.017, 1.011, 1.007]
    assert [round(m - log(x), 4) for x, m in RATIOS.items()] == [.3974, .2148, .1612, .1565, .1545, .1544] and round(2 * GAMMA - 1, 4) == .1544
    assert [round(m, 2) for m in RATIOS.values()] == [2.7, 4.82, 7.07, 9.37, 13.97, 20.88]
    assert len(str(int(e ** 100))) == 44 and 5000000 < e ** ((2 * GAMMA - 1) * 100) < 5100000
    assert all(abs(folded(x) / x / log(x) - 1) <= 1 / log(x) for x in range(2, 3000))
    gaps = [harmonic(x) - log(x) for x in (1, 10, 100, 1000)]
    assert [round(g, 3) for g in gaps] == [1, .626, .582, .578] and round(GAMMA, 3) == .577 and round(1 - GAMMA, 3) == .423
    assert all(GAMMA < harmonic(x) - log(x) < GAMMA + 1 / x for x in range(1, 2000))
    assert round(harmonic(100) - RATIOS[100], 3) == .367 and round(harmonic(1000) - RATIOS[1000], 3) == .416
    assert max(abs(f) / sqrt(x) for x, f in enumerate(fence(100000)) if x) < 1
    phi = phis(10000)
    assert phi[1:11] == [1, 1, 2, 2, 4, 2, 6, 4, 6, 4] and sum(phi[1:11]) == 32
    assert [2 * sum(phi[1:n + 1]) - 1 for n in (10, 100, 1000, 10000)] == [63, 6087, 608383, 60794971] and round(6 / pi ** 2, 4) == .6079
    assert sum(gcd(a, b) == 1 for a in range(1, 101) for b in range(1, 101)) == 6087 and round(3 / pi ** 2, 3) == .304
    product, rows = 1, []
    for p in (2, 3, 5, 7, 11, 13):
        product *= 1 - 1 / p ** 2
        rows.append(round(product, 4))
    assert rows == [.75, .6667, .64, .6269, .6218, .6181] and round(1 / GAMMA, 2) == 1.73
    assert [VISITORS[n] for n in (24, 120, 720)] == [8, 16, 30] and all(VISITORS[factorial(k)] >= k for k in range(1, 9))
    left = [(a, b) for a in range(1, 7) for b in range(1, 7) if (a % 2 or b % 2) and (a % 3 or b % 3)]
    assert len(left) == 24 == 36 - 9 - 4 + 1 and all(5040 % k == 0 for k in range(1, 11))
