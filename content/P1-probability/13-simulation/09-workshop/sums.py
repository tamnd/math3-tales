"""The numbers of the workshop of P1 Chapter 13: invented throws, a pancake and 100 peas, twenty fences, the puzzles."""
from math import asin, comb, cos, exp, hypot, pi, sin, sqrt

BIG, TIMES = 2_147_483_647, 16_807
SEVEN, PEAS, EIGHT = 700, 745, 800  # the clock in the hall on the morning after
TRUE = 11 / 15
MINE = 'HTHHTTHTHTTTHHTHTTHTHHHTTHTHTTHHHHTHTTHTTTHTHHTHHTTHTHTHHTHTTTHHTHTTHHTHTTHTHHHTHTTHTHHTTHTTTHTHHTHT'


def fair(start, turns):
    out, x = [], start
    for _ in range(turns):
        x = TIMES * x % BIG
        out.append(x / BIG)
    return out


def longest(page):
    best = run = 1
    for a, b in zip(page, page[1:], strict=False):
        run = run + 1 if a == b else 1
        best = max(best, run)
    return best


def changes(page):
    return sum(a != b for a, b in zip(page, page[1:], strict=False))


def short(n, k):
    """The chance that n throws of a fair coin have no row longer than k."""
    rows = [1.0] + [0.0] * (k - 1)
    for _ in range(n - 1):
        rows = [sum(rows) / 2] + [r / 2 for r in rows[:-1]]
    return sum(rows)


# ---- the pancake: a tray of 30 by 20 centimetres
def edge(a):
    """The distance of the edge from the middle of the pancake in the direction a."""
    return 9.0 + .9 * cos(2 * a) - .8 * sin(3 * a) + .5 * cos(5 * a + 1)


MIDDLE = (14.6, 10.1)


def inside(x, y):
    dx, dy = x - MIDDLE[0], y - MIDDLE[1]
    r = hypot(dx, dy)
    if not r:
        return True
    a = asin(dy / r) if dx >= 0 else pi - asin(dy / r)
    return r < edge(a)


AREA = sum(edge(2 * pi * k / 100_000) ** 2 for k in range(100_000)) * pi / 100_000
DIGITS = [int(10 * u) for u in fair(PEAS, 600)]
LOOSE = [((10 * a + b + .5) * .3, (10 * c + d + .5) * .2) for a, b, c, d in zip(*[iter(DIGITS[:400])] * 4, strict=True)]
FIELDS = [((10 * (k % 10) + DIGITS[400 + 2 * k] + .5) * .3, (10 * (k // 10) + DIGITS[401 + 2 * k] + .5) * .2) for k in range(100)]


def share(field):
    """The part of the small field that the pancake covers."""
    i, j = field % 10, field // 10
    return sum(inside((10 * i + a + .5) * .3, (10 * j + b + .5) * .2) for a in range(10) for b in range(10)) / 100


# ---- the fences
def nights(u):
    here = u[0] < 2 / 5
    count = int(here)
    for v in u[1:]:
        here = v < (1 / 2 if here else 1 / 3)
        count += here
    return count


def fences(rounds, start=SEVEN):
    """Twenty means with their give or take, each from so many rounds of three nights."""
    u, out = fair(start, 60 * rounds), []
    for k in range(20):
        part = u[3 * k * rounds:3 * (k + 1) * rounds]
        q = sum(nights(part[3 * i:3 * i + 3]) > 0 for i in range(rounds)) / rounds
        out.append((q, 1.96 * sqrt(q * (1 - q) / (rounds - 1))))
    return out


FENCES = {n: fences(n) for n in (100, 400, 1600)}


def missing(rows):
    return [k for k, (q, e) in enumerate(rows, 1) if abs(q - TRUE) > e]


def misses(rounds):
    """The exact chance that one fence misses the true share."""
    total = 0
    for k in range(rounds + 1):
        q = k / rounds
        if abs(q - TRUE) > 1.96 * sqrt(q * (1 - q) / (rounds - 1)):
            total += comb(rounds, k) * 11**k * 4 ** (rounds - k) / 15**rounds
    return total


THROWN = ''.join('H' if u < .5 else 'T' for u in fair(EIGHT, 100))

def larger(n, p, k):
    """The chance of at least k in n independent trials."""
    return sum(comb(n, j) * p**j * (1 - p) ** (n - j) for j in range(k, n + 1))


if __name__ == '__main__':
    # one hundred throws
    assert len(MINE) == 100 and (MINE.count('H'), changes(MINE), longest(MINE)) == (49, 65, 4)
    assert (THROWN.count('H'), changes(THROWN), longest(THROWN)) == (50, 42, 8)
    assert round(sqrt(99 / 4), 2) == 4.97 and round(1000 * short(100, 4)) == 28 and round(1000 * (short(100, 9) - short(100, 4))) == 885
    good = [2, 4, 8, 16]  # pages of 1, 2, 3, 4 letters without a row of five
    while len(good) < 100:
        good.append(sum(good[-4:]))
    assert good[4] == 30 and abs(good[99] / 2**100 - short(100, 4)) < 1e-12
    assert [round(1 - short(100, k), 3) for k in (4, 5, 6)] == [.972, .807, .542]  # the friend
    # the pancake
    loose, fields = sum(inside(*p) for p in LOOSE), sum(inside(*p) for p in FIELDS)
    q, parts = AREA / 600, [share(k) for k in range(100)]
    assert round(AREA) == 257 and (loose, fields) == (40, 39) and (6 * loose, 6 * fields) == (240, 234)
    assert round(1.96 * 600 * sqrt(.4 * .6 / 99)) == 58
    assert round(600 * sqrt(q * (1 - q) / 100)) == 30 and round(6 * sqrt(sum(p * (1 - p) for p in parts))) == 12
    assert sum(0 < p < 1 for p in parts) == 29 and abs(6 * sum(parts) - AREA) < 1
    wide = [sum(inside((10 * i + a + .5) * .6, (10 * j + b + .5) * .4) for a in range(10) for b in range(10)) / 100 for i in range(5) for j in range(5)]
    assert round(600 * sqrt(q * (1 - q) / 25)) == 59 and round(24 * sqrt(sum(p * (1 - p) for p in wide))) == 33
    # the fences
    assert round(1.96 * sqrt(TRUE * (1 - TRUE) / 19), 2) == .2 and 20 * (3 + 2 * .6 / 9) < 63  # 20 rounds, and a slip with 0 is drawn again
    assert [missing(FENCES[n]) for n in (100, 400, 1600)] == [[8], [10, 15, 16, 19], [4]]
    assert [round(sum(e for _, e in FENCES[n]) / 20, 3) for n in (100, 400, 1600)] == [.085, .043, .022]
    lost = [misses(n) for n in (100, 400, 1600)]
    print('misses', lost, 'four or more of twenty', larger(20, lost[1], 4))
    assert [round(100 * a, 1) for a in lost] == [4.4, 5.5, 4.8] and round(100 * larger(20, lost[1], 4)) == 2
    # the puzzles
    x, y, three, two = 1, 1, [1], [1]
    for _ in range(6):
        x, y = 3 * x % 7, 2 * y % 7
        three.append(x)
        two.append(y)
    assert three == [1, 3, 2, 6, 4, 5, 1] and two == [1, 2, 4, 1, 2, 4, 1]
    assert abs(12 * sqrt(.49) - 8.4) < 1e-12
    assert int(36 * .7712) == 27 == 4 * 6 + 3 and round(36 * .7712, 2) == 27.76
    assert abs(1 / 6 + 1 / 3 - 1 / 2) < 1e-12 and abs(6 / 5 + 1 - 2.2) < 1e-12
    assert round(1000 * exp(-2) / 4) == 34 and round(1 - .95**20, 2) == .64
    first = [1 / 2]
    for k in range(1_000_000):
        first.append(first[-1] * (2 * k + 1) / (2 * k + 4))
    mean = sum(c * (k + 1) / (2 * k + 1) for k, c in enumerate(first))
    print('share of heads at the stop', mean, pi / 4, first[:3])
    assert abs(mean - pi / 4) < .001 and first[:3] == [1 / 2, 1 / 8, 1 / 16]
