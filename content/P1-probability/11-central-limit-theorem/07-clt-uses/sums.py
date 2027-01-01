"""Check of the numbers of the tale "The Order for the Great Fair"."""
from math import comb, erfc, sqrt
from random import Random

# how many of the hundred guests want 0, 1, ..., 6 buns
WANTS = (10, 20, 25, 22, 14, 6, 3)
ASKED = sum(WANTS)
MEAN = sum(x * k for x, k in enumerate(WANTS)) / ASKED
S = sqrt(sum(k * (x - MEAN) ** 2 for x, k in enumerate(WANTS)) / (ASKED - 1))
GUESTS = 10_000
WHEEL = (0, 0, 0, 1, 4)
START, CLERKS = 5, 50


def below(x):
    """The area under the normal curve to the left of x."""
    return erfc(-x / sqrt(2)) / 2


def tea(k):
    """The chance of k or more heads among 100 coins."""
    return sum(comb(100, j) for j in range(k, 101)) / 2 ** 100


def one(rng, n=100):
    """The interval of one clerk who watches n turns of the market wheel."""
    x = [rng.choice(WHEEL) for _ in range(n)]
    m = sum(x) / n
    s = sqrt((sum(a * a for a in x) - n * m * m) / (n - 1))
    return m - 1.96 * s / sqrt(n), m + 1.96 * s / sqrt(n)


def clerks(start=START, count=CLERKS):
    rng = Random(start)
    return [one(rng) for _ in range(count)]


def spread(asked):
    """The spread of (what 10 000 guests want) - (10 000 times the mean of the asked ones)."""
    return sqrt(GUESTS * 1.5 ** 2 + (GUESTS * 1.5) ** 2 / asked)


def order(asked):
    return 24_000 + 1.645 * spread(asked)


if __name__ == '__main__':
    # tea
    rows = [(k, round(tea(k), 4), round(1 - below((k - 50) / 5), 4), round(1 - below((k - .5 - 50) / 5), 4)) for k in (55, 60, 65)]
    assert rows == [(55, .1841, .1587, .1841), (60, .0284, .0228, .0287), (65, .0018, .0013, .0019)], rows
    # the hundred guests
    assert ASKED == 100 and sum(x * k for x, k in enumerate(WANTS)) == 240 and MEAN == 2.4
    assert sum(x * x * k for x, k in enumerate(WANTS)) == 800 and round((800 - 576) / 99, 2) == 2.26 and round(S, 1) == 1.5
    assert round(1.96 * .15, 2) == .29 and round(below(1.96) - below(-1.96), 3) == .95 and round(1 - below(1.645), 3) == .05
    # the clerks
    missed = [k for k, (a, b) in enumerate(clerks(), 1) if not a <= 1 <= b]
    assert missed == [6, 12, 42], missed
    exact = 0
    for four in range(101):
        for ones in range(101 - four):
            p = comb(100, four) * comb(100 - four, ones) * .2 ** (four + ones) * .6 ** (100 - four - ones)
            m = (ones + 4 * four) / 100
            s = sqrt(max(0, ones + 16 * four - 100 * m * m) / 99)
            exact += p * (abs(m - 1) <= .196 * s)
    assert round(exact, 3) == .943, exact
    # the order
    assert round(1.5 * sqrt(GUESTS)) == 150 and round(.15 * GUESTS) == 1500 and round(spread(100), 1) == 1507.5
    assert round(24_000 + 1.645 * 150) == 24_247
    assert [round(order(n)) for n in (100, 400, 900, 2500)] == [26_480, 25_258, 24_859, 24_552]
    assert round(1 - below(247 / spread(100)), 2) == .43
    # a second way: a true law, a hundred asked guests, and then the fair, 4000 times with a fixed start
    rng, short, early = Random(3), 0, 0
    values = [x for x, k in enumerate(WANTS) for _ in range(k)]
    spread1 = sqrt(800 / 100 - 2.4 ** 2)
    for _ in range(4000):
        asked = [rng.choice(values) for _ in range(100)]
        m = sum(asked) / 100
        s = sqrt(sum((x - m) ** 2 for x in asked) / 99)
        want = rng.gauss(24_000, 100 * spread1)
        short += want > 10_000 * m + 1.645 * sqrt(GUESTS * s * s + (GUESTS * s) ** 2 / 100)
        early += want > 10_000 * m + 1.645 * 100 * s
    assert abs(short / 4000 - .05) < .012 and abs(early / 4000 - .43) < .025, (short, early)
    # the queue, the numbers of questions, the poll
    assert round(1.96 * 1.2 / 20, 2) == .12
    assert round(41_000 + 1.645 * sqrt(GUESTS * 1.2 ** 2 + (GUESTS * 1.2) ** 2 / 400), -3) == 42_000
    assert 864 < (1.96 * 1.5 / .1) ** 2 < 865 and 1067 < (1.96 / .06) ** 2 < 1068
    assert round((400 / 2 + 1.645 * 10 - 200), 2) == 16.45 and round(1.96 * 2 / 20, 3) == .196
    print('ok')
