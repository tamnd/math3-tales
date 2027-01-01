"""The numbers of P1 4.4: hats that come back in any order, and the sum by columns."""
from fractions import Fraction as F
from itertools import permutations
from math import comb, exp, factorial
from random import Random

GUESTS = 50
ORDERS = list(permutations(range(3)))        # ORDERS[i][k] is the hat that guest k gets
GUST = F(1, 10)


def right(order):
    return sum(h == k for k, h in enumerate(order))


def none(n):
    """The number of orders of n hats with no hat right."""
    a, b = 1, 0
    for k in range(1, n):
        a, b = b, k * (a + b)
    return a if n == 0 else b


def law(n):
    """The chance of k right hats among n, for k = 0 to n."""
    return [F(comb(n, k) * none(n - k), factorial(n)) for k in range(n + 1)]


def mean(chances, g=lambda k: k):
    return sum(g(k) * p for k, p in enumerate(chances))


def binomial(n, p):
    return [comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]


if __name__ == '__main__':
    assert len(str(factorial(50))) == 65
    assert sorted(map(right, ORDERS), reverse=True) == [3, 1, 1, 1, 0, 0] and sum(map(right, ORDERS)) == 6
    # each column holds two ones
    assert all(sum(o[k] == k for o in ORDERS) == 2 for k in range(3))
    four = [right(o) for o in permutations(range(4))]
    assert [four.count(k) for k in range(5)] == [9, 8, 6, 0, 1] and sum(four) == 24 == 9 * 0 + 8 * 1 + 6 * 2 + 1 * 4
    assert all(sum(o[k] == k for o in permutations(range(4))) == 6 for k in range(4))
    # two ways: the exact law, and all orders
    for n in range(1, 8):
        count = [0] * (n + 1)
        for o in permutations(range(n)):
            count[right(o)] += 1
        assert [F(c, factorial(n)) for c in count] == law(n)
    for n in (3, 4, 10, 50):
        assert sum(law(n)) == 1 == mean(law(n)) and law(n)[n - 1] == 0
    # both of two guests, among three
    assert F(sum(o[0] == 0 and o[1] == 1 for o in ORDERS), 6) == F(1, 6) != F(1, 9)
    # nobody right
    assert law(3)[0] == F(1, 3) and round(float(law(50)[0]), 3) == .368 and abs(float(law(50)[0]) - exp(-1)) < 1e-12
    # as many pennies for each right guest as there are right guests
    assert mean(law(3), lambda k: k * k) == 2 == F(0 * 2 + 1 * 3 + 9 * 1, 6) and mean(law(50), lambda k: k * k) == 2
    # double the prize and three pennies more
    assert mean(law(3), lambda k: 2 * k + 3) == 5
    # the simulation: 20,000 parties of fifty guests, start number 12
    rng, s = Random(12), 0
    for _ in range(20_000):
        o = list(range(50))
        rng.shuffle(o)
        s += right(o)
    assert abs(s / 20_000 - 1) < .03
    # fifty umbrellas, each broken with the chance 1/10: alone, or all by one gust
    assert mean(binomial(50, GUST)) == 5 == 50 * GUST and round(float(binomial(50, GUST)[0]), 3) == .005
    # think about it
    assert F(sum(a + b for a in range(1, 7) for b in range(1, 7)), 36) == 7 and 10 * F(1, 6) == F(5, 3)
    assert F(1, 2) * 1 + F(1, 2) * 1 == 1 and mean([F(1, 2), 0, F(1, 2)]) == 1        # two guests
    print('ok')
