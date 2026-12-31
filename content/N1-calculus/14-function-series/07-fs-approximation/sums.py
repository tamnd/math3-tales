"""The curve with handles: every number of N1 14.7. Run it, and it checks itself."""
from math import comb, cos, exp, lgamma, log, pi


def valley(x):
    """The valley with a sharp bottom at 1/2, height in metres."""
    return abs(x - .5)


def zigzag(x, n=30):
    """The hill of Tale 14.6."""
    total = 0
    for k in range(n):
        y = 2**k * x % 1
        total += min(y, 1 - y) / 2**k
    return total


def weights(n, x):
    """How much each of the handles 0 to n counts at the place x."""
    return [comb(n, k) * x**k * (1 - x)**(n - k) for k in range(n + 1)]


def curve(heights, x):
    """The rounds of the threads: replace neighbours by a point between them until one number is left."""
    row = list(heights)
    while len(row) > 1:
        row = [(1 - x) * a + x * b for a, b in zip(row, row[1:], strict=False)]
    return row[0]


def handles(f, n):
    return [f(k / n) for k in range(n + 1)]


def through(f, n, x):
    """The polynomial of degree at most n that goes through all handles."""
    total = 0
    for k in range(n + 1):
        part = f(k / n)
        for j in range(n + 1):
            if j != k:
                part *= (n * x - j) / (k - j)
        total += part
    return total


def crowded(f, n, x):
    """The polynomial through n + 1 points of f that stand closer together towards both ends."""
    top = low = 0
    for k in range(n + 1):
        place = (1 - cos(pi * k / n)) / 2
        if abs(x - place) < 1e-13:
            return f(place)
        share = (-1)**k * (.5 if k in (0, n) else 1) / (x - place)
        top, low = top + share * f(place), low + share
    return top / low


def middle(n):
    """How far the wire with n + 1 handles is above the middle of the hill, for even n; handles beyond nine spreads weigh nothing."""
    wide, start = min(n // 2, int(4.5 * n**.5)), lgamma(n + 1) - n * log(2)
    step = wide // 20000 | 1
    pairs = [(exp(start - lgamma(n // 2 + j + 1) - lgamma(n // 2 - j + 1)), zigzag(.5 + j / n, 45)) for j in range(-wide, wide + 1, step)]
    return sum(w * h for w, h in pairs) / sum(w for w, _ in pairs) - .5


def gap(g, f, points=400):
    return max(abs(g(i / points) - f(i / points)) for i in range(points + 1))


if __name__ == '__main__':
    five = handles(valley, 4)
    assert [round(curve(five, x), 3) for x in (0, .25, .5, .75, 1)] == [.5, .277, .188, .277, .5]
    row, rounds = five, []
    while len(row) > 1:
        row = [(a + b) / 2 for a, b in zip(row, row[1:], strict=False)]
        rounds.append(row)
    assert rounds == [[.375, .125, .125, .375], [.25, .125, .25], [.1875, .1875], [.1875]]
    # the beads and the weights give the same wire
    for n in (4, 11):
        for x in (.1, .3, .77):
            by_weight = sum(w * h for w, h in zip(weights(n, x), handles(zigzag, n), strict=True))
            assert abs(by_weight - curve(handles(zigzag, n), x)) < 1e-12
    for n, through_all, wire in ((4, '0.074', .188), (10, '0.33', .123), (16, '5.6', .098), (20, '48', .088)):
        assert f'{gap(lambda x, n=n: through(valley, n, x), valley, 2000):.2g}' == through_all
        assert round(gap(lambda x, n=n: curve(handles(valley, n), x), valley), 3) == wire
    assert [round(curve(handles(valley, n), .5), 3) for n in (4, 16, 64, 256)] == [.188, .098, .05, .025]
    assert [round(w, 2) for w in weights(4, .3)] == [.24, .41, .26, .08, .01]
    # the average squared distance is x(1-x)/n, and the far handles weigh at most 1/(4 n d d)
    for n in (4, 16, 64, 256):
        for x in (.1, .3, .5):
            assert abs(sum(w * (k / n - x)**2 for k, w in enumerate(weights(n, x))) - x * (1 - x) / n) < 1e-12
            assert sum(w for k, w in enumerate(weights(n, x)) if abs(k / n - x) >= .1) <= 1 / (4 * n * .01)
    wire = [sum(w * h for w, h in zip(weights(256, i / 1024), handles(zigzag, 256), strict=True)) for i in range(1025)]
    assert round(max(abs(wire[i] - zigzag(i / 1024)) for i in range(1025)), 2) == .08
    # the numerical example for the far handles, and the price of one millimetre
    assert abs(.25 / 100 / .1**2 - .25) < 1e-12 and abs(.25 / 1000 / .1**2 - .025) < 1e-12
    assert abs(middle(256) - (curve(handles(zigzag, 256), .5) - .5)) < 1e-6
    assert 2**24 > 16e6 and middle(2**24) > .001
    assert round(gap(lambda x: crowded(valley, 20, x), valley, 2000), 3) == .015
    assert gap(lambda x: crowded(zigzag, 256, x), zigzag, 4096) < .01
    print('ok')
