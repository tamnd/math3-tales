"""The numbers of the workshop of P1 Chapter 7: spaghetti on a round lid, two odd dice, and thirty-six cards."""
import random
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import cos, erf, exp, hypot, log, pi, sqrt

LID = 10                                    # the radius of the lid in centimetres
MEANS = {'rim': 4 / pi, 'radius': pi / 2, 'lentil': 4 / 3}      # the mean length of the piece on the lid, in radii
ODD = (1, 2, 2, 3, 3, 4), (1, 3, 4, 5, 6, 8)
STRIPS = [[d.count(k) for k in range(1, 9)] for d in ODD]
LOW = (2, 4, 6)                             # the start of the game: low cards on the left, in the middle, on the right
SIDE = 12


def distance(way, g):
    """The distance of the middle of the piece from the centre of the lid."""
    if way == 'rim':
        return abs(cos(pi * (g.random() - g.random())))
    if way == 'radius':
        return g.random()
    while True:
        d = hypot(2 * g.random() - 1, 2 * g.random() - 1)
        if d < 1:
            return d


def evening(way, n=20, seed=11):
    g = random.Random(seed)
    return LID * sum(2 * sqrt(1 - distance(way, g) ** 2) for _ in range(n)) / n


def sums(first, second):
    return dict(sorted(Counter(a + b for a in first for b in second).items()))


def cov(low):
    """The covariance of the drift -1, 0, 1 and the height 0 (low) or 1 (high) for 36 cards, twelve in each column."""
    return Q(sum(x * (SIDE - v) for x, v in zip((-1, 0, 1), low, strict=True)), 3 * SIDE)


def independent(low):
    return all(Q(v, 36) == Q(12, 36) * Q(sum(low), 36) for v in low)


ALL = [(a, 12 - a - c, c) for a in range(13) for c in range(13 - a)]


def below(t):
    return (1 + erf(t / sqrt(2))) / 2


if __name__ == '__main__':
    # the lid: the means by a sum over many thin parts, and one evening
    n = 200_000
    mid = [(k + .5) / n for k in range(n)]
    assert abs(sum(2 * cos(pi / 2 * u) for u in mid) / n - MEANS['rim']) < 1e-6
    assert abs(sum(2 * sqrt(1 - d * d) for d in mid) / n - MEANS['radius']) < 1e-6
    assert abs(sum(2 * sqrt(1 - d * d) * 2 * d for d in mid) / n - MEANS['lentil']) < 1e-6
    assert [round(10 * m, 1) for m in MEANS.values()] == [12.7, 15.7, 13.3]
    for w, m in MEANS.items():
        assert abs(evening(w, 100_000, 5) - 10 * m) < .08
    assert {w: round(evening(w), 1) for w in MEANS} == {'rim': 10.7, 'radius': 15.1, 'lentil': 13.6}
    late = sum(evening('rim', 20, 2 * k) > evening('lentil', 20, 2 * k + 1) for k in range(4000)) / 4000
    assert .3 < late < .4, late                       # about one evening of three has the other order
    assert round(2 / pi, 2) == .64 and Q(2, 3) > .64       # mean distances: lentil 2/3, rim 2/pi
    # the dice
    plain = tuple(range(1, 7))
    assert sums(*ODD) == sums(plain, plain) == {s: 6 - abs(s - 7) for s in range(2, 13)}
    assert STRIPS == [[1, 2, 2, 1, 0, 0, 0, 0], [1, 0, 1, 1, 1, 1, 0, 1]]
    assert Q(sum(a == b for a, b in product(*ODD)), 36) == Q(4, 36) and Q(sum(a == b for a, b in product(plain, plain)), 36) == Q(6, 36)
    # the cards
    zero = [low for low in ALL if cov(low) == 0]
    assert zero == [(a, 12 - 2 * a, a) for a in range(7)] and [low for low in ALL if independent(low)] == [(4, 4, 4)]
    assert cov(LOW) == Q(-4, 36) and max(map(cov, ALL)) == cov((12, 0, 0)) == Q(1, 3) == -min(map(cov, ALL))
    assert all(cov(low) == Q(low[0] - low[2], 36) for low in ALL) and len(ALL) == 91
    # puzzles
    assert Q(3, 10) * Q(4, 10) == Q(12, 100) and 1 - Q(3, 4) ** 2 == Q(7, 16)
    assert Q(19 - 4 - 9, 2) == 3 and Q(3, 2 * 3) == Q(1, 2) and 4 + 9 - 2 * 3 == 7
    assert (36 * Q(1, 3) * Q(2, 3) - 2 * 36 * Q(1, 6) * Q(5, 6)) / 2 == -1
    assert abs(1 - exp(-log(2)) - .5) < 1e-12 and round(sqrt(2 * log(2)), 2) == 1.18
    assert round(below(3.5 / (7 * sqrt(.75))), 2) == .72 and round(3.5 / (7 * sqrt(.75)), 2) == .58
    g = random.Random(8)
    t = [(60 * g.random(), 60 * g.random()) for _ in range(200_000)]
    assert abs(sum(abs(a - b) <= 15 for a, b in t) / 2e5 - 7 / 16) < .004
    assert abs(sum(max(a, b) for a, b in t) / 2e5 / 60 - 2 / 3) < .004
    print('ok')
