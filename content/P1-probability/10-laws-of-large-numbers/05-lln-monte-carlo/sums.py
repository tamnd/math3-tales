"""The numbers of P1 10.5: rain on a square yard with a round pond, the profile of a dune, and rain that is not even."""
import random
from math import ceil, erf, exp, log, pi, sqrt

START = 1713
YARD = 400  # square metres: 20 by 20
AREA = sqrt(pi) / 2 * erf(2)  # the area under e^(-x^2) from 0 to 2
MARKS = (100, 1000, 10_000, 100_000, 1_000_000)


def band(n, doubt=.05):
    """How near a mean of n numbers between 0 and 1 is to its true value, by Hoeffding, but for the doubt."""
    return sqrt(log(2 / doubt) / (2 * n))


def drops(n, start=START):
    """n drops on a yard from -1 to 1 in both directions."""
    r = random.Random(start)
    return [(2 * r.random() - 1, 2 * r.random() - 1) for _ in range(n)]


def pond(marks=MARKS, start=START, edge=0.0):
    """The share of plops at each mark. With the chance `edge` a drop comes from the gutter and falls on stone."""
    r, hits, out = random.Random(start), 0, {}
    last = max(marks)
    want = set(marks)
    for n in range(1, last + 1):
        x, y = 2 * r.random() - 1, 2 * r.random() - 1
        if x * x + y * y < 1 and not (edge and r.random() < edge):
            hits += 1
        if n in want:
            out[n] = hits / n
    return out


def g(x):
    return exp(-x * x)


def dune(n, start=START):
    """The mean height at n random places, times the length 2."""
    r = random.Random(start)
    return 2 * sum(g(2 * r.random()) for _ in range(n)) / n


def both_ways(times=400, n=1000, start=START):
    """Many repeated estimates of the area of the dune: by counting hits in the frame 2 by 1, and by the mean height."""
    r, a, b = random.Random(start), [], []
    for _ in range(times):
        hits = heights = 0
        for _ in range(n):
            h = g(2 * r.random())
            hits += r.random() < h
            heights += h
        a.append(2 * hits / n)
        b.append(2 * heights / n)
    return a, b


def strips(n):
    """The area of the dune with n strips of equal width whose tops are straight."""
    w = 2 / n
    return w * ((g(0) + g(2)) / 2 + sum(g(k * w) for k in range(1, n)))


if __name__ == '__main__':
    p = pond()
    for n in MARKS:
        print(n, round(YARD * p[n], 2), '+-', round(YARD * band(n), 2), 'pi', round(4 * p[n], 5))
        assert abs(p[n] - pi / 4) < band(n)
    q = pond(edge=.1)
    print('gutter', [(n, round(YARD * q[n], 1)) for n in MARKS], round(YARD * .9 * pi / 4, 1))
    print('plops in the first 300 drops', sum(x * x + y * y < 1 for x, y in drops(300)))
    print('dune', [(n, round(dune(n), 4)) for n in (10, 100, 1000, 10_000, 100_000)], AREA)
    print('strips', strips(10), strips(100))
    assert round(strips(10), 4) == .8818 and round(strips(100), 4) == round(AREA, 4) == .8821
    assert 10_000 / 3600 < 3 and round(YARD * band(10_000), 1) == 5.4
    mean, square = AREA / 2, sqrt(pi / 2) / 2 * erf(2 * sqrt(2)) / 2
    hit, height = mean * (1 - mean), square - mean ** 2
    print('variances', hit, height, height / hit)
    a, b = both_ways()
    print('spread', sqrt(sum((x - AREA) ** 2 for x in a) / len(a)), sqrt(sum((x - AREA) ** 2 for x in b) / len(b)))
    assert ceil(log(40) / (2 * .01 ** 2)) == 18_445
    print('days for ten million seconds', 10 ** 7 / 86_400, 'band', YARD * band(10 ** 7), 'usual', YARD * sqrt(pi / 4 * (1 - pi / 4) / 100))
    print('ball', pi / 6)
    print('ok')
