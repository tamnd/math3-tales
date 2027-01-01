"""Check of the numbers of the tale "How Good Is the Hill?"."""
from math import comb, erfc, exp, lgamma, log, sqrt
from random import Random

PROMISE = .4748
# the laws: equally likely values
COIN, DIE, WHEEL = (0, 1), (1, 2, 3, 4, 5, 6), (0, 0, 0, 1, 4)
NS = (4, 25, 100, 400)
THIRTY = 30


def below(x):
    """The area under the normal curve to the left of x."""
    return erfc(-x / sqrt(2)) / 2


def law(values, n):
    """The law of a sum of n independent draws, as a list from the sum 0 on."""
    out = [1.0]
    for _ in range(n):
        new = [0.0] * (len(out) + max(values))
        for a, p in enumerate(out):
            for x in values:
                new[a + x] += p / len(values)
        out = new
    return out


def shape(values):
    """Mean, spread, and the number that measures the shape: mean cube of the distance, divided by the cube of the spread."""
    m = sum(values) / len(values)
    s = sqrt(sum((x - m) ** 2 for x in values) / len(values))
    return m, s, sum(abs(x - m) ** 3 for x in values) / len(values) / s ** 3


def gap(values, n):
    """The largest gap between the standardized sum and the hill, looked for at both ends of each step."""
    m, s, _ = shape(values)
    best = height = 0.0
    for a, p in enumerate(law(values, n)):
        hill = below((a - n * m) / s / sqrt(n))
        best = max(best, abs(height - hill), abs(height + p - hill))
        height += p
    return best


def later(n, x):
    """The chance that n independent waiting times with the mean 1 together are longer than x."""
    total, term = 0.0, exp(-x)
    for k in range(n):
        total += term
        term *= x / (k + 1)
    return total


def waiting_gap(n):
    return max(abs(1 - later(n, n + i / 200 * sqrt(n)) - below(i / 200)) for i in range(int(-200 * sqrt(n)), 1200))


# mean cube of the distance of a waiting time from its mean 1: 12/e - 2
WAITING = 12 / exp(1) - 2


def waiting_curve(x, n=THIRTY):
    """The density of the sum of n waiting times."""
    out = exp(-x)
    for k in range(1, n):
        out *= x / k
    return out


if __name__ == '__main__':
    table = {name: [round(gap(v, n), 3) for n in NS] for name, v in (('coin', COIN), ('die', DIE), ('wheel', WHEEL))}
    table['waiting'] = [round(waiting_gap(n), 3) for n in NS]
    assert table == {'coin': [.188, .079, .040, .020], 'die': [.059, .023, .012, .006], 'wheel': [.136, .043, .021, .011],
                     'waiting': [.067, .027, .013, .007]}, table
    assert [round(sqrt(n) * gap(COIN, n), 3) for n in NS] == [.375, .396, .398, .399]
    shapes = (1, shape(DIE)[2], shape(WHEEL)[2], WAITING)
    assert [round(r, 2) for r in shapes] == [1, 1.28, 1.61, 2.41] and [round(PROMISE * r / 10, 3) for r in shapes] == [.047, .061, .077, .115]
    # the wheel by hand: distances 1, 1, 1, 0, 3
    assert sum(d ** 3 for d in (1, 1, 1, 0, 3)) / 5 == 6 and round(2.4 ** 1.5, 2) == 3.72
    # the coin: half of the chance of 50 heads
    assert abs(gap(COIN, 100) - comb(100, 50) / 2 ** 101) < 1e-12 and round(comb(100, 50) / 2 ** 100, 4) == .0796
    # the mean cube of the distance, by adding thin strips
    strips = sum(abs(x - 1) ** 3 * exp(-x) * .001 for x in (.0005 + .001 * i for i in range(60_000)))
    assert abs(strips - WAITING) < 1e-4
    z = 2.326
    x = THIRTY + z * sqrt(THIRTY)
    assert round(x, 1) == 42.7 and round(2 * THIRTY - x, 1) == 17.3 and round(1 - below(z), 4) == .0100
    assert round(later(THIRTY, x), 4) == .0170 and round(1 - later(THIRTY, 2 * THIRTY - x), 4) == .0034
    assert round(1 / .0170) == 59 and round(1 / .0034, -1) == 290
    assert round(later(THIRTY, THIRTY + sqrt(THIRTY)), 3) == .157 and round(1 - below(1), 3) == .159
    assert round(waiting_gap(THIRTY), 3) == .024 and round(PROMISE * WAITING / sqrt(THIRTY), 2) == .21
    # the same bell for larger groups, each term taken through its logarithm
    for n, chance, one in ((30, .0170, 59), (300, .0123, 81), (3000, .0107, 93)):
        late = n + z * sqrt(n)
        p = sum(exp(k * log(late) - late - lgamma(k + 1)) for k in range(n))
        assert round(p, 4) == chance and round(1 / p) == one, (n, p)
    assert round(300 + z * sqrt(300), 1) == 340.3
    # a second way: thirty waiting times, 40 000 times with a fixed start
    rng, runs = Random(1), 40_000
    long = sum(sum(rng.expovariate(1) for _ in range(THIRTY)) > x for _ in range(runs)) / runs
    assert abs(long - .0170) < .002, long
    # how many terms make the promise 0.01, and the coin with thirty throws
    assert 2254 < (100 * PROMISE) ** 2 < 2255 and round(gap(COIN, THIRTY), 3) == .072 and PROMISE / sqrt(THIRTY) < .09
    assert round((100 * PROMISE * WAITING) ** 2, -2) == 13_100
    # the coin with 1 in 1000, thrown 1000 times
    assert round(.999 ** 1000, 2) == .37
    # the lopsided coin of the question: chance 1/10, sixteen throws
    assert round((.9 ** 2 + .1 ** 2) / .3, 2) == 2.73 and round(PROMISE * (.9 ** 2 + .1 ** 2) / .3 / 20, 3) == .065
    print('ok')
