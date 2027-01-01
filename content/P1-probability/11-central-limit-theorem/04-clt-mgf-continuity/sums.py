"""Check of the numbers of the tale "Compare the Hangers"."""
from fractions import Fraction
from math import comb, e, exp, factorial, isclose, log

WHEEL = (0, 0, 0, 1, 4)
MEAN = 2                                  # tubas on an average day
PLACES = (-1, .5, 1)
VISITORS = (10, 100, 1000)


def wheel(t):
    """The hanger of the market wheel."""
    return sum(exp(t * x) for x in WHEEL) / 5


def crowd(n, t):
    """The hanger of the number of tubas for n visitors, by the power."""
    return (1 + MEAN * (exp(t) - 1) / n) ** n


def rare(t):
    """The hanger of the law of Poisson with the mean 2."""
    return exp(MEAN * (exp(t) - 1))


def sold(n, k):
    """The exact chance of k tubas for n visitors."""
    p = Fraction(MEAN, n)
    return comb(n, k) * p ** k * (1 - p) ** (n - k)


def poisson(k):
    """The chance of k tubas in the limit."""
    return exp(-MEAN) * MEAN ** k / factorial(k)


def parcel(n, t):
    """The hanger of the parcel that weighs n with the chance 1/n."""
    return 1 - 1 / n + exp(t * n) / n


if __name__ == '__main__':
    assert sum(n + 1 for n in range(1, 10001)) == 50_015_000
    # the scale
    assert [round(exp(x / 2), 2) for x in WHEEL] == [1, 1, 1, 1.65, 7.39] and round((3 + 1.65 + 7.39) / 5, 2) == 2.41 == round(wheel(.5), 2)
    assert wheel(0) == rare(0) == crowd(10, 0) == 1
    # the power against the mean over all bars
    for n in (2, 10, 60):
        for t in PLACES:
            assert isclose(crowd(n, t), sum(float(sold(n, k)) * exp(t * k) for k in range(n + 1)), rel_tol=1e-12)
    for t in PLACES:
        assert isclose(rare(t), sum(poisson(k) * exp(t * k) for k in range(80)), rel_tol=1e-12)
    # powers with a base near 1
    assert [round((1 + 1 / n) ** n, 3) for n in VISITORS] == [2.594, 2.705, 2.717] and round(e, 3) == 2.718
    assert [round(n * log(1 + 1 / n), 4) for n in VISITORS] == [.9531, .995, .9995]
    c = MEAN * (e - 1)
    assert round(c, 2) == 3.44 and round(exp(c), 2) == 31.08
    table = {t: [round(crowd(n, t), 2) for n in VISITORS] + [round(rare(t), 2)] for t in PLACES}
    assert table == {-1: [.26, .28, .28, .28], .5: [3.39, 3.63, 3.66, 3.66], 1: [19.18, 29.34, 30.90, 31.08]}, table
    # the tubas
    rows = [[round(float(sold(n, k)), 3) for k in range(3)] + [round(1 - sum(float(sold(n, k)) for k in range(3)), 3)] for n in VISITORS]
    rows.append([round(poisson(k), 3) for k in range(3)] + [round(1 - sum(poisson(k) for k in range(3)), 3)])
    assert rows == [[.107, .268, .302, .322], [.133, .271, .273, .323], [.135, .271, .271, .323], [.135, .271, .271, .323]], rows
    assert round(1 / poisson(0), 1) == 7.4 and round(1 / float(sold(10, 0)), 1) == 9.3
    # nothing can run away
    assert round(rare(1) / exp(10), 4) == .0014 and round(exp(10)) == 22026 and 1 - sum(poisson(k) for k in range(10)) < .0014
    assert all(1 - sum(float(sold(n, k)) for k in range(10)) < crowd(n, 1) / exp(10) for n in VISITORS)
    # the parcel
    assert round(parcel(10, 1), 1) == 2203.5 and [round(1 - 1 / n, 3) for n in (2, 10, 100)] == [.5, .9, .99]
    assert parcel(20, 1) > 24_000_000 and parcel(100, .1) > 200
    # the empty hook: density 3/x^4 from 1 on, mean 3/2, variance 3/4
    steps = 200_000
    grid = [(i + .5) / steps for i in range(steps)]            # x = 1/u
    first, second = (sum(3 * u * u * u ** -r for u in grid) / steps for r in (1, 2))
    assert abs(first - 1.5) < 1e-4 and abs(second - first ** 2 - .75) < 1e-3
    assert exp(.1 * 300) * 3 / 300 ** 4 > 1000 > exp(.1 * 100) * 3 / 100 ** 4
    # questions
    assert [round((1 - 1 / n) ** n, 3) for n in (6, 1000)] == [.335, .368] and round(1 / e, 3) == .368
    assert round((1 + .05 / 12) ** 12, 4) == 1.0512 and round(exp(.05), 4) == 1.0513
    print('ok')
