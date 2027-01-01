"""The numbers of A2 14.5. Jars are columns, and a bowl is a mixture of all jars with numbers from chance."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import e, gcd, sqrt
from random import Random

POTS = ((1, 0, 2), (0, 1, 1))  # carrots, peas, onions
JARS = ((1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (3, 1))  # ladles from each pot
DICE = (4, 3, 2, 1, 1, 1)
BOWLS = ((12, 9), (24, 18), (13, 20))


def bowl(dice):
    """The ladles of each pot in the bowl, and the three amounts."""
    p, q = (sum(d * jar[i] for d, jar in zip(dice, JARS, strict=True)) for i in (0, 1))
    return (p, q), tuple(p * a + q * b for a, b in zip(*POTS, strict=True))


def same_line(table):
    """The chance that two bowls are multiples, from the number of ways to each pair (p, q)."""
    lines = Counter()
    for (p, q), ways in table.items():
        g = gcd(p, q)
        lines[p // g, q // g] += ways
    total = sum(table.values())
    return F(sum(w * w for w in lines.values()), total ** 2), F(sum(w ** 3 for w in lines.values()), total ** 3)


SIX = Counter(bowl(d)[0] for d in product(range(1, 7), repeat=6))
SUM99 = Counter({0: 1})
for _ in range(99):
    SUM99 = sum((Counter({s + d: w for s, w in SUM99.items()}) for d in range(1, 7)), Counter())
HUNDRED = Counter({(s, d): w for s, w in SUM99.items() for d in range(1, 7)})


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def square_up(columns):
    """Arrows of length 1 at right angles with the same span."""
    out = []
    for w in columns:
        for _ in range(2):
            for q in out:
                c = dot(w, q)
                w = [x - c * y for x, y in zip(w, q, strict=True)]
        size = sqrt(dot(w, w))
        out.append([x / size for x in w])
    return out


def miss(sigma, Q):
    """The largest stretching of what the bowls miss of the plate with sigma on the diagonal."""
    def clean(v):
        for q in Q:
            c = dot(v, q)
            v = [x - c * y for x, y in zip(v, q, strict=True)]
        return v
    v = clean([1.0] * len(sigma))
    size = 0
    for _ in range(60):
        v = clean([s * s * x for s, x in zip(sigma, clean(v), strict=True)])
        size = sqrt(dot(v, v))
        v = [x / size for x in v]
    return sqrt(size)


SIGMA = [.85 ** j for j in range(60)]
K = 10


def mean_error(extra, power, draws=20):
    """The mean error in units of the best error with ten arrows."""
    rng, total = Random(14), 0
    for _ in range(draws):
        bowls = [[s ** (2 * power + 1) * rng.gauss(0, 1) for s in SIGMA] for _ in range(K + extra)]
        total += miss(SIGMA, square_up(bowls))
    return total / draws / SIGMA[K]


def halko(extra):
    tail = sqrt(sum(s * s for s in SIGMA[K:]))
    return ((1 + sqrt(K / (extra - 1))) * SIGMA[K] + e * sqrt(K + extra) / extra * tail) / SIGMA[K]


if __name__ == '__main__':
    throws = ((4, 3, 2, 1, 1, 1), (1, 2, 1, 3, 4, 4), (1, 6, 2, 1, 5, 1), (3, 6, 1, 4, 2, 5))
    assert [bowl(d) for d in throws] == [((12, 9), (12, 9, 33)), ((24, 18), (24, 18, 66)), ((13, 20), (13, 20, 46)), ((29, 20), (29, 20, 78))]
    # the rule onions = a carrots + b peas from bowls 1 and 3
    det = 12 * 20 - 13 * 9
    assert det != 0 and (F(33 * 20 - 46 * 9, det), F(12 * 46 - 13 * 33, det)) == (2, 1)
    assert sum(SIX.values()) == 6 ** 6 == 46656 and round(1 / same_line(SIX)[0]) == 144
    assert round(float(same_line(HUNDRED)[0]), 4) == .0028
    table = {0: (2.27, 1.25, 1), 2: (1.68, .92, .72), 5: (1.28, .54, .44), 10: (.66, .25, .20)}
    for extra, row in table.items():
        found = mean_error(extra, 0), mean_error(extra, 1), SIGMA[K + extra] / SIGMA[K]
        assert all(abs(x - y) < .0051 for x, y in zip(found, row, strict=True)), (extra, found)
    assert 4.3 < halko(10) < 4.4
