"""Check of the numbers of the tale "Terms That Are Not Alike"."""
from math import atan, cos, erfc, exp, pi, sin, sqrt, tan
from random import Random
from statistics import median

# kind of goods: (pieces, mean in kg, spread in kg)
CART = ((300, .15, .03), (40, 1.0, .2), (60, .5, .3))
MEAN = sum(n * m for n, m, _ in CART)
VARIANCE = sum(n * s * s for n, _, s in CART)
SPREAD = sqrt(VARIANCE)
COWS = (300, 340)
WHEEL = (0, 0, 0, 1, 4)
START, SPOTS = 11, 1000


def below(x):
    """The area under the normal curve to the left of x."""
    return erfc(-x / sqrt(2)) / 2


def steps(sizes):
    """The law of a sum of independent steps to the left or to the right."""
    out = {0: 1.0}
    for size in sizes:
        new = {}
        for a, p in out.items():
            for x in (a - size, a + size):
                new[x] = new.get(x, 0) + p / 2
        out = new
    return out


def share(sizes):
    """The share of the largest step in the variance."""
    return max(sizes) ** 2 / sum(x * x for x in sizes)


def riders(t):
    """The mean place of the five fields of the wheel on the carousel."""
    return sum(cos(t * x) for x in WHEEL) / 5, sum(sin(t * x) for x in WHEEL) / 5


def spots(n=SPOTS, start=START):
    """The spots of the lantern alone, in the same night as in means."""
    rng = Random(start)
    out = []
    for _ in range(n):
        out.append(tan(pi * (rng.random() - .5)))
        rng.choice(WHEEL)
    return out


def means(n=SPOTS, start=START):
    """The mean of the first 1, 2, ..., n spots of the lantern, and of as many turns of the wheel."""
    rng = Random(start)
    a = b = 0
    lantern, wheel = [], []
    for k in range(1, n + 1):
        a += tan(pi * (rng.random() - .5))
        b += rng.choice(WHEEL)
        lantern.append(a / k)
        wheel.append(b / k)
    return lantern, wheel


if __name__ == '__main__':
    assert round(MEAN, 6) == 115 and round(VARIANCE, 2) == 7.27 and round(SPREAD, 2) == 2.70
    assert [round(n * s * s, 2) for n, _, s in CART] == [.27, 1.6, 5.4] and round(.3 ** 2 / VARIANCE, 3) == .012
    assert round(5 / SPREAD, 2) == 1.85 and round(1 - below(5 / SPREAD), 3) == .032 and round(1 / .032) == 31
    # a second way: fish and lamps with lopsided laws, 6000 carts with a fixed start
    rng = Random(4)
    heavy = 0
    for _ in range(6000):
        total = sum(rng.uniform(.15 - .03 * sqrt(3), .15 + .03 * sqrt(3)) for _ in range(300))
        total += sum(1.4 if rng.random() < .2 else .9 for _ in range(40))
        total += sum(2 * rng.betavariate(11 / 6, 5.5) for _ in range(60))
        heavy += total > 120
    assert abs(heavy / 6000 - .032) < .007, heavy
    # the cows
    cow = (COWS[1] - COWS[0]) ** 2 / 4
    assert cow == 400 and round(cow / (cow + VARIANCE), 2) == .98 and round(sqrt(cow + VARIANCE), 1) == 20.2
    # among the goods between the two cows: at least 10 kg from both, that is 3.7 spreads
    assert 1 - below(10 / SPREAD) < .0002 and round(below(10 / 20.18) - below(-10 / 20.18), 2) == .38
    # steps
    shares = [(n, round(100 * share(range(1, n + 1))), round(100 * share([2 ** k for k in range(n)]))) for n in (4, 10, 100)]
    assert shares == [(4, 53, 75), (10, 26, 75), (100, 3, 75)], shares
    flat = steps((1, 2, 4, 8))
    assert sorted(flat) == list(range(-15, 16, 2)) and set(flat.values()) == {1 / 16}
    ten = steps(range(1, 11))
    assert abs(sum(ten.values()) - 1) < 1e-12 and sum(k * k for k in range(1, 11)) == 385
    assert max(abs(sum(p for a, p in ten.items() if a <= x) - below((x + 1) / sqrt(385))) for x in range(-55, 56, 2)) < .009
    assert round(sum(1 / k ** 2 for k in range(101, 10 ** 6)), 4) == .0099
    assert [round(x, 2) for x in riders(pi / 4)] == [.54, .14]
    lantern, wheel = means()
    assert [round(lantern[n - 1], 2) for n in (1, 10, 100, 1000)] == [-.15, .73, .91, 3.28]
    assert [round(wheel[n - 1], 2) for n in (1, 10, 100, 1000)] == [4, 2.2, 1.12, .94]
    night = spots()
    assert abs(sum(night) / SPOTS - lantern[-1]) < 1e-9 and [round(median(night[:n]), 2) for n in (1, 10, 100, 1000)] == [-.15, -.11, -.15, -.05]
    # the parcel: the days on which its jump k is more than a tenth of the spread of the sum
    assert [round(100 * sum(10 * k > sqrt(n) for k in range(1, n + 1)) / n, 1) for n in (25, 400, 10000)] == [100, 99.5, 99.9]
    assert [10 > sqrt(n) for n in (25, 400, 10000)] == [True, False, False]
    assert round(max(ten.values()), 3) == .039
    assert abs(atan(1) / pi * 2 - .5) < 1e-15
    # far from 0 by more than 1: always one half, tried with means of 100 spots
    rng = Random(START)
    far = sum(abs(sum(tan(pi * (rng.random() - .5)) for _ in range(100)) / 100) > 1 for _ in range(4000)) / 4000
    assert abs(far - .5) < .024, far
    # the box that divides by 2: the carousel value of the lantern is e^(-|t|)
    for t in (.5, 1.5):
        cut, m = 400, 400_000
        value = 2 * cut / m * sum(cos(t * (i + .5) * cut / m) / (1 + ((i + .5) * cut / m) ** 2) for i in range(m)) / pi
        assert abs(value - exp(-t)) < .003, value
        assert abs(exp(-t / 2) ** 2 - exp(-t)) < 1e-15
    print('ok')
