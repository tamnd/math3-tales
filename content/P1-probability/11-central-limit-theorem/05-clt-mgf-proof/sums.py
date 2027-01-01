"""Check of the numbers of the tale "Why Always This One"."""
from fractions import Fraction
from math import cosh, erfc, exp, isclose, log, sqrt

WHEEL, MIRROR = (0, 0, 0, 1, 4), (2, 2, 2, 1, -2)
VAR = Fraction(12, 5)
SIGMA = sqrt(2.4)
LOPSIDED = sum(((x - 1) / SIGMA) ** 3 for x in WHEEL) / 5      # the mean of the cubes for one turn
FOURTH = sum(((x - 1) / SIGMA) ** 4 for x in WHEEL) / 5


def below(x):
    """The area under the normal curve to the left of x."""
    return erfc(-x / sqrt(2)) / 2


def one(fields, s):
    """The hanger of one standardized turn."""
    return sum(exp(s * (x - 1) / SIGMA) for x in fields) / 5


def many(fields, n, t):
    """The hanger of the standardized sum of n turns."""
    return one(fields, t / sqrt(n)) ** n


def law(fields, n):
    """The law of the sum of n turns: a dictionary."""
    out = {0: 1.0}
    for _ in range(n):
        new = {}
        for a, p in out.items():
            for x in fields:
                new[a + x] = new.get(a + x, 0) + p / 5
        out = new
    return out


def passes(fields, k):
    """The law after k passes through the box: the places and the chances."""
    n = 2 ** k
    return [((a - n) / (SIGMA * sqrt(n)), p) for a, p in sorted(law(fields, n).items())]


if __name__ == '__main__':
    for fields in (WHEEL, MIRROR):
        assert sum(fields) == 5 and sum(Fraction((x - 1) ** 2, 5) for x in fields) == VAR
    assert sorted(2 - x for x in WHEEL) == sorted(MIRROR)
    assert round(LOPSIDED, 3) == 1.291 and round(LOPSIDED / 6, 3) == .215
    # the box: a coin becomes three places, the hill stays
    assert isclose(cosh(1 / sqrt(2)) ** 2, .25 * exp(-sqrt(2)) + .5 + .25 * exp(sqrt(2)))
    assert all(isclose(exp((t / sqrt(2)) ** 2 / 2) ** 2, exp(t * t / 2)) for t in (-2, .3, 1.7))
    # the four parts at one pass
    assert [round(2 / sqrt(2) ** k, 2) for k in (1, 2, 3, 4)] == [1.41, 1, .71, .5]
    assert [round(1024 / sqrt(1024) ** k, 4) for k in (1, 2, 3, 4)] == [32, 1, .0312, .001]
    # the table at t = 1
    rows = [(n, round(LOPSIDED / 6 / sqrt(n), 4), round(n * (one(WHEEL, 1 / sqrt(n)) - 1), 4), round(many(WHEEL, n, 1), 4)) for n in (1, 16, 100, 10000)]
    assert rows == [(1, .2152, .9015, 1.9015), (16, .0538, .5621, 1.7376), (100, .0215, .5228, 1.6844), (10000, .0022, .5022, 1.6523)], rows
    assert round(exp(.5), 4) == 1.6487
    assert all(abs(n * (one(WHEEL, 1 / sqrt(n)) - 1) - .5 - LOPSIDED / 6 / sqrt(n)) < .14 / n for n in (16, 100, 10000))
    # the hanger of the sum, by the law itself
    assert isclose(many(WHEEL, 16, 1), sum(p * exp(x) for x, p in passes(WHEEL, 4)), rel_tol=1e-12)
    # all parts from the third on together, without signs: s ten times smaller, they at least 1000 times smaller
    rest = [sum(exp(s * y) - 1 - s * y - (s * y) ** 2 / 2 for y in (abs(x - 1) / SIGMA for x in WHEEL)) for s in (1, .1, .01)]
    assert rest[0] > 1000 * rest[1] > 10 ** 6 * rest[2]
    # picture 4: the coin comes from below, the wheel from above
    assert all(log(cosh(t)) < 4 * log(cosh(t / 2)) < 16 * log(cosh(t / 4)) < t * t / 2 for t in (.3, .6, .9, 1.2))
    assert all(log(many(WHEEL, 1, t)) > log(many(WHEEL, 16, t)) > log(many(WHEEL, 100, t)) > t * t / 2 for t in (.3, .6, .9, 1.2))
    # two wheels, one hill
    chances = [round(sum(p for a, p in law(fields, 100).items() if a > 131), 3) for fields in (WHEEL, MIRROR)]
    print(chances, 1 - below(31.5 / sqrt(240)))
    print([round(sum(p for a, p in law(fields, 400).items() if a > 462), 4) for fields in (WHEEL, MIRROR)], 1 - below(62.5 / sqrt(960)))
    # questions
    print([(n, round(log(cosh(2 / sqrt(n))) * n, 3)) for n in (1, 4, 16)])
    print('ok')
