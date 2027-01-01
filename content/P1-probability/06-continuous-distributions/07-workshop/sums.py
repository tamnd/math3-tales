"""The numbers of the workshop of P1 6: sixty cubes of sugar, thirty lines, twenty spins, two bills and nine puzzles."""
from fractions import Fraction as F
from math import atan, erf, exp, factorial, log, pi, radians, sqrt, tan
from random import Random
from statistics import fmean, median, pstdev

CUBES, CUBE_SEED = 60, 42
LINE_SEED, SPIN_SEED, ROW_SEED = 9, 2, 9
MEAN = 10  # months for the lamp, and also hours for the candle
PRICE, DARK = 1, 4  # coins for a new lamp or candle, and for the dark after an accident


def cubes(rounds, seed=CUBE_SEED):
    """Each cube falls with its marked face up with the chance 1/6 and is then taken away."""
    r, left = Random(seed), [CUBES]
    for _ in range(rounds):
        left.append(sum(r.random() >= 1 / 6 for _ in range(left[-1])))
    return left


EXPECT = [CUBES * F(5, 6)**k for k in range(13)]
EVENING = cubes(12)

_r = Random(LINE_SEED)
LINES = [round(_r.gauss(96, 6)) for _ in range(30)]
MIDDLE, SPREAD = fmean(LINES), pstdev(LINES)

_r = Random(SPIN_SEED)
STEEP = [round(tan(radians(round(180 * _r.random() - 90))), 1) for _ in range(20)]


def phi(z):
    return (1 + erf(z / sqrt(2))) / 2


def lamp(age):
    """The accidents per lamp and the months of light per lamp, if it is changed at this age."""
    gone = 1 - exp(-age / MEAN)
    return gone, MEAN * gone


def candle(age):
    """The same for a candle that burns out uniformly between 8 and 12 hours."""
    age = min(age, 12)
    gone = max(0, (age - 8) / 4)
    return gone, age if age <= 8 else gone * (8 + age) / 2 + (1 - gone) * age


def bill(thing, age):
    """Coins for 100 hours or 100 months of light, on average."""
    gone, light = thing(age)
    return 100 * (PRICE + DARK * gone) / light


def bill_by_chance(end, age, n=200000, seed=1):
    r, coins, light = Random(seed), 0, 0
    for _ in range(n):
        t = end(r)
        coins += PRICE + DARK * (t < age)
        light += min(t, age)
    return 100 * coins / light


def row(age, seed=ROW_SEED, length=100):
    """Candles one after another for 100 hours: the end of each and whether it went out by itself."""
    r, t, out = Random(seed), 0, []
    while t < length:
        x = r.uniform(8, 12)
        t += min(x, age)
        out.append((min(t, length), x < age and t < length))
    return out


if __name__ == '__main__':
    def near(a, b, d):
        assert abs(a - b) <= .5000001 * 10**-d, (a, b)

    # First experiment.
    for k, v in ((0, 60), (1, 50), (2, 41.7), (3, 34.7), (4, 28.9), (8, 14.0), (12, 6.7)):
        near(float(EXPECT[k]), v, 1)
    assert [EVENING[k] for k in (0, 1, 2, 3, 4, 8, 12)] == [60, 48, 41, 34, 29, 15, 6], EVENING
    near(29 / 60, .48, 2), near(15 / 29, .52, 2), near((5 / 6)**4, .48, 2)
    # On average a cube lies there for the sixth time when its marked face comes: sum of k (5/6)^(k-1) / 6.
    near(sum(k * (5 / 6)**(k - 1) / 6 for k in range(1, 400)), 6, 9)

    # The two bills: by the formula, by counting 1000 pieces, and by chance.
    for a, v in ((4, 25), (8, 12.5), (10, 31.6), (12, 50)):
        near(bill(candle, a), v, 1)
        assert abs(bill_by_chance(lambda r: r.uniform(8, 12), a) / v - 1) < .01
    for a, v in ((3, 78.6), (10, 55.8), (20, 51.6), (30, 50.5), (1e9, 50)):
        near(bill(lamp, a), v, 1)
        assert abs(bill_by_chance(lambda r: r.expovariate(.1), a) / v - 1) < .02
    near((1000 + 4 * 500) / (500 * 10 + 500 * 9) * 100, 31.6, 1)
    near((1000 + 4 * 632) / 6320 * 100, 55.8, 1)
    for burn, v in ((741, 78.6), (135, 51.6), (50, 50.5)):  # the row of Tale 6.2
        near((1000 + 4 * (1000 - burn)) / (10 * (1000 - burn)) * 100, v, 1)
    assert min(range(1, 13), key=lambda a: bill(candle, a)) == 8
    assert min((k / 100 for k in range(100, 1201)), key=lambda a: bill(candle, a)) == 8
    assert all(bill(lamp, a) > bill(lamp, a + 1) > 50 for a in range(1, 100))
    assert bill(lamp, 2) < 110 and bill(candle, 1) == 100

    # Second experiment.
    assert MIDDLE == 95 and len(LINES) == 30 and (min(LINES), max(LINES)) == (82, 105)
    near(SPREAD, 5.5, 1)
    under = lambda v: (1 + erf((v - 95) / SPREAD / sqrt(2))) / 2
    near(30 * (under(90) - under(85)), 4.4, 1)
    assert sum(85 < v <= 90 for v in LINES) == 7
    assert sum(abs(v - 95) <= SPREAD for v in LINES) == 20 and sum(abs(v - 95) <= 2 * SPREAD for v in LINES) == 29
    near(30 * (2 * phi(1) - 1), 20.5, 1), near(30 * (2 * phi(2) - 1), 28.6, 1)
    near(sum((v - 100)**2 for v in LINES) / 30, 55.5, 1), near(SPREAD**2, 30.5, 1)
    assert [sum(a < v <= a + 5 for v in LINES) for a in (80, 85, 90, 95, 100)] == [1, 7, 8, 9, 5]

    # Third experiment.
    for k, m, d in ((5, 1.14, 1.7), (10, .71, .45), (15, .39, .3), (20, 3.42, .3)):
        near(fmean(STEEP[:k]), m, 2), near(median(STEEP[:k]), d, 2)
    assert STEEP[15] == 57.3 and max(STEEP) == 57.3
    assert sum(abs(v) < 1 for v in STEEP) == 12 and sum(abs(a + b) < 2 for a, b in zip(STEEP[::2], STEEP[1::2], strict=False)) == 5
    r = Random(6)
    won = [sum(abs(fmean(tan(pi * (r.random() - .5)) for _ in range(n))) < 1 for _ in range(2000)) for n in (1, 10, 100)]
    assert all(abs(w / 2000 - .5) < .04 for w in won), won
    near(2 * phi(1) - 1, .683, 3), near(2 * phi(sqrt(10)) - 1, .998, 3)
    assert 2 * phi(10) - 1 > 1 - 1e-12

    # Puzzles.
    assert F(5, 20) == F(1, 4) and 1 / F(1, 2) == 2 and 1 / F(1, 3) == 3
    assert [1000 * F(4, 5)**k for k in (2, 3, 4)] == [640, 512, F(4096, 10)]
    near(1000 * sqrt(.8), 894, 0)
    near(phi(2) - phi(-1), .819, 3), near(.9772 - (1 - .8413), .8185, 4)
    p = sum(exp(-2) * 2**k / factorial(k) for k in range(3))
    near(p, .68, 2), near(p, 5 * exp(-2), 9), near(sqrt(3 * 16), 6.9, 1)
    assert F(5, 6) * 8 == F(20, 3) and F(1, 2)**5 == F(1, 32)  # 6 hours 40 minutes after eight
    # The same mean from the days themselves: the last of five uniform numbers.
    r = Random(1)
    near(fmean(max(r.random() for _ in range(5)) for _ in range(200000)), 5 / 6, 2)
    errors = [1, -2, 0, 1, 0]
    assert sum(errors) == 0 and sum(e * e for e in errors) == 6
    near(sqrt(10), 3.2, 1)

    def cut(c):
        """The average size of the steepness among those of size at most c: midpoints of the angle."""
        n, top = 200000, atan(c)
        return fmean(tan(top * (k + .5) / n) for k in range(n))
    assert 2.9 < cut(100) < 3 and 4.4 < cut(1000) < 4.45, (cut(100), cut(1000))
    near(cut(100), log(1 + 1e4) / (2 * 1.5607966), 3)
    for u, m, t, c in ((.0668, 4, .7, 188), (.5, 30, 6.9, 200), (.9332, 56, 27.1, 212)):
        near(60 * u, m, 0), near(-10 * log(1 - u), t, 1), near(phi((c - 200) / 8), u, 4)
    print('sums of the workshop of P1 6: right')
