"""The numbers of P1 5.5: a cake with 100 raisins, a night with shooting stars, fifty streets."""
import random
from fractions import Fraction
from math import comb, exp, factorial

PIECES, RAISINS = 50, 100


def poisson(m, k):
    return exp(-m) * m ** k / factorial(k)


def binom(n, p, k):
    return comb(n, k) * p ** k * (1 - p) ** (n - k)


def throw(things, places, seed):
    """Throw things into places, with a fixed start."""
    rng, count = random.Random(seed), [0] * places
    for _ in range(things):
        count[rng.randrange(places)] += 1
    return count


def night(rate, hours, seed):
    """The times of a night in minutes."""
    rng, t, out = random.Random(seed), 0, []
    while (t := t + rng.expovariate(rate)) < hours:
        out.append(60 * t)
    return out


def tally(count, last):
    return [count.count(k) for k in range(last)] + [sum(c >= last for c in count)]


CAKE = throw(RAISINS, PIECES, 2505)
LUMPS = [10 * c for c in throw(10, PIECES, 505)]
MONTH = throw(30, 50, 505)
NIGHT = night(6, 4, 505)
EXPECTED = [50 * poisson(2, k) for k in range(5)] + [50 * (1 - sum(poisson(2, k) for k in range(5)))]


def nobody(most, crowns=30, streets=50):
    """The exact chance that no street gets more than `most` crowns."""
    row = [Fraction(1)] + [Fraction(0)] * crowns
    for _ in range(streets):
        row = [sum(row[j - i] / factorial(i) for i in range(min(most, j) + 1)) for j in range(crowns + 1)]
    return float(row[crowns] * factorial(crowns) / streets ** crowns)


if __name__ == '__main__':
    # the cake
    assert tally(CAKE, 5) == [6, 15, 12, 10, 5, 2] and sum(CAKE) == 100 and max(CAKE) == 6
    assert [round(e, 1) for e in EXPECTED] == [6.8, 13.5, 13.5, 9.0, 4.5, 2.6]
    assert round(sum(c * c for c in CAKE) / 50 - 4, 2) == 1.88 and Fraction(100, 50) * Fraction(49, 50) == Fraction(196, 100)
    assert round(exp(-2), 3) == .135 and round(.98 ** 100, 3) == .133
    even = Fraction(factorial(100), 2 ** 50 * 50 ** 100)
    assert 1e-27 < even < 1.1e-27
    # lumps of ten raisins
    assert round(50 * .98 ** 10) == 41 and Fraction(100 * 10 * 49, 2500) == Fraction(196, 10) and LUMPS.count(0) >= 40
    # how far the variance of a well stirred cake is from the mean
    rng, inside, top = random.Random(1), 0, 0
    for _ in range(20000):
        c = [0] * 50
        for _ in range(100):
            c[rng.randrange(50)] += 1
        v = sum(x * x for x in c) / 50 - 4
        inside, top = inside + (1.2 <= v <= 2.8), max(top, v)
    assert round(inside / 200) == 97 and top < 5
    assert Fraction(10, 50) * Fraction(49, 50) == Fraction(196, 1000)
    # the stars
    assert round(poisson(6, 6), 3) == .161
    assert [round((1 - 6 / n) ** (n // 6), 3) for n in (60, 3600)] == [.349, .368] and round(exp(-1), 3) == .368
    assert [round(exp(-m / 10), 3) for m in (10, 20, 30, 60)] == [.368, .135, .050, .002]
    gaps = [b - a for a, b in zip(NIGHT, NIGHT[1:], strict=False)]
    assert len(NIGHT) == 19 and round(max(gaps)) == 34 and min(gaps) < .25
    # fifty streets
    assert tally(MONTH, 3) == [26, 19, 4, 1] and sum(MONTH) == 30
    three = 1 - sum(binom(30, 1 / 50, k) for k in range(3))
    assert round(three, 3) == .022 and round(1 / three) == 46 and round(50 * three, 2) == 1.09
    assert round(1 - nobody(2), 2) == .72
    # a second way for the last number: 20000 months, the error is about 0.003
    rng, seen = random.Random(5), 0
    for _ in range(20000):
        count = {}
        for _ in range(30):
            s = rng.randrange(50)
            count[s] = count.get(s, 0) + 1
        seen += max(count.values()) > 2
    assert abs(seen / 20000 - (1 - nobody(2))) < .013
    # the answers and the history notes
    assert round(exp(-2), 3) == .135 and round(576 * exp(-537 / 576), 2) == 226.74 and round(365 * .001, 3) == .365
    assert 229 + 211 + 93 + 35 + 7 + 1 == 576 and round(537 / 576, 2) == .93
    print('ok')
