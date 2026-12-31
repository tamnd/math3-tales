"""The numbers of tale 10.7: Oliver's five seats, a thousand posts in the first ten metres, the crate of the widest strip, a good row inside a fine row."""
import os
import random
import sys
from fractions import Fraction as F
from math import log

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from meadow import depth, equal, garden, inside, outside, whole

SEATS = [14, 37, 52, 75, 88]


def total(posts, seats, f=depth):
    """The sum with one seat in each strip."""
    assert all(a <= t <= b for a, b, t in zip(posts, posts[1:], seats, strict=False))
    return sum(f(t) * (b - a) for a, b, t in zip(posts, posts[1:], seats, strict=False))


def middle(posts):
    return [(a + b) / F(2) for a, b in zip(posts, posts[1:], strict=False)]


FIVE = equal(5)

if __name__ == '__main__':
    assert [depth(t) for t in SEATS] == [F('21.96'), F('33.69'), F('47.04'), F('76.25'), F('97.44')]
    assert [20 * depth(t) for t in SEATS] == [F('439.2'), F('673.8'), F('940.8'), 1525, F('1948.8')]
    assert total(FIVE, SEATS) == F('5527.6') and total(FIVE, middle(FIVE)) == 5300 and (inside(FIVE), outside(FIVE)) == (4400, 6400)
    # equal strips: the two ends and the middle
    for n in (5, 50, 500):
        p = equal(n)
        assert outside(p) - inside(p) == F(10000, n) and whole(0, 100) - total(p, middle(p)) == F(10000, 12 * n * n)
    assert (inside(equal(50)), outside(equal(50)), total(equal(50), middle(equal(50)))) == (5234, 5434, 5333)
    assert [float(x) for x in (inside(equal(500)), outside(equal(500)), total(equal(500), middle(equal(500))))] == [5323.34, 5343.34, 5333.33]
    # a thousand strips of one centimetre, and one of ninety metres
    p = [F(k, 100) for k in range(1001)] + [F(100)]
    assert len(p) == 1002 and (depth(10) * 90, depth(100) * 90) == (1890, 10800) and round(whole(0, 10), 1) == round(F(610, 3), 1)
    assert round(inside(p)) == 2093 and round(outside(p)) == 11003
    # the crate of unequal strips is no larger than the widest strip times 100
    rng = random.Random(7)
    for _ in range(60):
        p = sorted({F(0), F(100), *(F(rng.randrange(1, 10000), 100) for _ in range(rng.randrange(1, 60)))})
        w = max(b - a for a, b in zip(p, p[1:], strict=False))
        s = [a + (b - a) * F(rng.randrange(0, 11), 10) for a, b in zip(p, p[1:], strict=False)]
        assert outside(p) - inside(p) <= 100 * w and abs(total(p, s) - whole(0, 100)) <= 100 * w
    # the garden: a good row of 60 strips, then any fine row
    good = equal(60, 0, 60)
    pairs = [sorted((garden(a), garden(b))) for a, b in zip(good, good[1:], strict=False)]
    low, high = sum(a for a, _ in pairs), sum(b for _, b in pairs)
    assert high - low == 18 and low < 360 < high and 59 * 9 * F(3, 1000) == F('1.593') and 18 + F('1.593') < 20
    six = equal(6, 0, 60)
    assert 5 * 9 * F(1, 10) == F('4.5') and len(six) - 2 == 5
    for _ in range(3):
        q = [F(0)]
        while q[-1] < 60:
            q.append(min(F(60), q[-1] + F(rng.randrange(100, 301), 100000)))
        s = [a + (b - a) * F(rng.randrange(0, 11), 10) for a, b in zip(q, q[1:], strict=False)]
        x = sum(float(garden(t)) * float(b - a) for a, b, t in zip(q, q[1:], s, strict=False))
        assert float(low) - 1.593 <= x <= float(high) + 1.593
    assert 2 * 9 * 1 == 18 and round(log(2), 4) == .6931
    # the box and the questions
    assert all(sum(F(k * k, n ** 3) for k in range(1, n + 1)) == F((n + 1) * (2 * n + 1), 6 * n * n) for n in (1, 10, 100))
    assert round(sum(F(k * k, 1000 ** 3) for k in range(1, 1001)), 4) == F('0.3338') and abs(sum(1 / (1000 + k) for k in range(1, 1001)) - log(2)) < 3e-4
    assert F(1, 2) * F(1, 4) ** 2 + F(1, 2) * F(3, 4) ** 2 + 1 * F(3, 2) ** 2 == F(41, 16) == F('2.5625')
    assert [round(sum(1 / (n + k) for k in range(1, n + 1)), 4) for n in (10, 100, 1000)] == [.6688, .6907, .6929]
    print('ok')
