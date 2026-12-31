"""The numbers of P1 10.6: the shore line, the curves that a coin makes of it, and a quay with a jump."""
import random
from fractions import Fraction as F
from math import comb, exp, lgamma, log

SHORE = ((F(0), F(2, 10)), (F(1, 4), F(8, 10)), (F(1, 2), F(3, 10)), (F(3, 4), F(6, 10)), (F(1), F(1, 10)))
START = 1713


def shore(x):
    """The height of the shore on the map at the place x between 0 and 1, straight between the five posts."""
    for (a, p), (b, q) in zip(SHORE, SHORE[1:], strict=False):
        if x <= b:
            return p + (q - p) * (x - a) / (b - a)
    raise ValueError(x)


def quay(x):
    """A shore with a jump at 1/2."""
    return .2 if x < .5 else .8


def weights(n, x):
    """The chances of 0, 1, ..., n heads for a coin with the chance x of heads."""
    if x in (0, 1):
        return [float(k == n * x) for k in range(n + 1)]
    if isinstance(x, F):
        return [comb(n, k) * x ** k * (1 - x) ** (n - k) for k in range(n + 1)]
    return [exp(lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) + k * log(x) + (n - k) * log(1 - x)) for k in range(n + 1)]


def curve(f, n, x):
    """The mean of f(share of heads) after n throws of a coin with the chance x of heads."""
    h = [float(f(F(k, n))) for k in range(n + 1)]
    return sum(w * v for w, v in zip(weights(n, x), h, strict=True))


def gap(n, steps=200):
    """The largest distance between the curve and the shore, on a net of places."""
    h = [float(shore(F(k, n))) for k in range(n + 1)]
    return max((abs(sum(w * v for w, v in zip(weights(n, j / steps), h, strict=True)) - float(shore(F(j, steps)))), j / steps) for j in range(steps + 1))


def thrown(n, x, times, start=START):
    """The mean height at the share of heads, over so many turns with n throws each."""
    r = random.Random(start)
    return sum(float(shore(F(sum(r.random() < x for _ in range(n)), n))) for _ in range(times)) / times


def outside(n, x, d):
    """The chance that the share of heads is at least d away from x."""
    return float(sum(w for k, w in enumerate(weights(n, F(x))) if abs(F(k, n) - F(x)) >= F(d)))


if __name__ == '__main__':
    w = weights(4, F(1, 4))
    assert [int(256 * v) for v in w] == [81, 108, 54, 12, 1]
    exact = sum(v * shore(F(k, 4)) for k, v in enumerate(w))
    print('n=4 at 1/4', exact, float(exact))
    assert [round(gap(n)[0], 3) for n in (4, 20, 100, 1000)] == [.307, .166, .076, .024]
    assert [round(curve(shore, n, .25), 3) for n in (4, 20, 100, 1000)] == [.493, .634, .724, .776]
    three = [curve(lambda t: {0: .2, F(1, 2): .8, 1: .4}[t], 2, x / 10) for x in range(11)]
    assert all(abs(v - (.2 + 1.2 * x / 10 - (x / 10) ** 2)) < 1e-12 for x, v in enumerate(three))
    for n in (4, 20, 100, 1000):
        print(n, 'at 1/4', round(curve(shore, n, .25), 3), 'at .3', round(curve(shore, n, .3), 3), 'gap', gap(n))
    print('.3', float(shore(F(3, 10))), 'thrown', thrown(20, .25, 1000), thrown(4, .25, 1000))
    print('outside', [(n, outside(n, '1/4', '1/10')) for n in (20, 100, 400)], [(n, 25 / n) for n in (20, 100, 400)])
    print('slope', max(abs((q - p) / (b - a)) for (a, p), (b, q) in zip(SHORE, SHORE[1:], strict=False)))
    print('quay', [curve(quay, n, .5) for n in (5, 21, 101)], curve(quay, 100, .5), [curve(quay, n, .4) for n in (5, 21, 101)])
    print('square', curve(lambda t: t * t, 10, .5), 'three posts', curve(lambda t: {0: .2, F(1, 2): .8, 1: .4}[t], 2, .5))
    # the row of the table that the text works out by hand, and the quay for an even number of throws
    assert 4 * F(1, 4) * F(3, 4) ** 3 == F(108, 256)
    assert all(abs(curve(quay, n, .5) - .5) < 1e-9 for n in (5, 21, 101))
    even = [curve(quay, n, .5) - .5 for n in (4, 20, 100, 1000)]
    print('quay, even', even)
    assert all(a > b > 0 for a, b in zip(even, even[1:], strict=False))
    assert gap(1000)[0] < .049
    print('ok')
