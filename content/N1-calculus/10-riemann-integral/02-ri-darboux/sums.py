"""The numbers of tale 10.2: two rows of posts, the garden, one more post, and all the posts together."""
import os
import random
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from meadow import depth, garden, inside, outside

RED, WHITE, BAD = [0, 50, 100], [0, 20, 80, 100], [0, 5, 10, 100]
ALL = sorted({*RED, *WHITE})
SUMS = {name: (inside(p), outside(p)) for name, p in (('red', RED), ('white', WHITE), ('all', ALL), ('bad', BAD))}


def ends(f, a, b, top):
    """The lowest and the highest value on [a, b] of a function that grows up to the place top and falls after it."""
    return min(f(a), f(b)), f(top) if a <= top <= b else max(f(a), f(b))


def low_high(f, posts, top):
    pairs = [(b - a, *ends(f, a, b, top)) for a, b in zip(posts, posts[1:], strict=False)]
    return sum(w * m for w, m, _ in pairs), sum(w * h for w, _, h in pairs)


if __name__ == '__main__':
    assert [depth(x) for x in ALL] == [20, 24, 45, 84, 120] and ALL == [0, 20, 50, 80, 100]
    assert SUMS['red'] == (3250, 8250) and SUMS['white'] == (3520, 7920) and SUMS['all'] == (4150, 6750)
    assert 50 * 20 + 50 * 45 == 3250 and 20 * 24 + 60 * 84 + 20 * 120 == 7920
    assert F(3 * 3250, 100) == F('97.5') and F(3 * 7920, 100) == F('237.6')
    assert SUMS['bad'][0] == F('2091.25') and inside([0, 100]) == 2000 and outside([0, 100]) == 12000
    # the strip from 50 to 100 before and after the post at 80
    assert (45 * 30, 45 * 20, 45 * 50, 84 * 20, 45 * 30 + 84 * 20) == (1350, 900, 2250, 1680, 3030)
    assert (120 * 30, 120 * 20, 120 * 50, 84 * 30, 84 * 30 + 120 * 20) == (3600, 2400, 6000, 2520, 4920)
    # the garden: the deepest place of the middle strip lies between its posts
    assert [garden(x) for x in (0, 20, 30, 40, 60)] == [0, 8, 9, 8, 0]
    assert low_high(garden, [0, 20, 40, 60], 30) == (160, 500)
    assert garden(1) == F('0.59') and garden(F(1, 10)) == F('0.0599') and garden(F(1, 100)) == F('0.005999')
    # any two rows, for the meadow and for the garden
    random.seed(1)
    for _ in range(300):
        for f, end, top in ((depth, 100, 100), (garden, 60, 30)):
            p, q = ([0, *sorted(random.sample(range(1, end), random.randint(0, 6))), end] for _ in range(2))
            r = sorted({*p, *q})
            (a, b), (c, d), (e, g) = (low_high(f, x, top) for x in (p, q, r))
            assert a <= e <= g <= d and c <= e and g <= b
    # the box: x squared on [-1, 2] with the posts -1, 0, 1, 2; the questions: 3 - x on [0, 2]
    assert 0 + 0 + 1 == 1 and 1 + 1 + 4 == 6
    fall = lambda x: 3 - F(x)
    assert low_high(fall, [0, F(1, 2), 2], 0) == (F('2.75'), F('5.25')) and low_high(fall, [0, F(1, 2), 1, 2], 0) == (F('3.25'), F('4.75'))
    print('ok')
