"""The numbers of N1 10.4: the waste of the cloth, pushed into one cupboard."""
import runpy
from fractions import Fraction as F
from itertools import pairwise
from math import pi, sin
from pathlib import Path

_m = runpy.run_path(str(Path(__file__).parent.parent/'01-ri-area'/'sums.py'), run_name='meadow')
inside, outside, river, posts, TRUE, PRICE = (_m[k] for k in ('inside', 'outside', 'river', 'posts', 'TRUE', 'PRICE'))

STEPS = ((13, 20), (37, 30), (62, 85), (88, 100), (101, 120))        # a bank with stairs: up to this place, this depth


def stairs(x):
    return next(d for end, d in STEPS if x < end)


def nose(x):
    """The river before the flood: up to 120 at 60, then back to 50."""
    return 20+100*sin(pi*x/120)**2 if x <= 60 else 120-70*((x-60)/40)**2


def pieces(f, n, top=None):
    """Lowest and highest place of the bank in each strip. The top of a hill may lie inside a strip."""
    out = []
    for k in range(n):
        a, b = 100*k/n, 100*(k+1)/n
        v = [f(a), f(b)]+([f(top)] if top is not None and a < top < b else [])
        out.append((min(v), max(v)))
    return out


def handbook_steps(x):
    """1 on (1/2, 1], 1/2 on (1/3, 1/2], and so on, and 0 at 0."""
    return F(0) if x == 0 else F(1, int(1/F(x)))


if __name__ == '__main__':
    assert [river(b)-river(a) for a, b in pairwise(range(0, 101, 10))] == list(range(1, 20, 2)) and sum(range(1, 20, 2)) == 100
    assert (river(80), river(90), river(100)) == (84, 101, 120) and [float(river(x)) for x in (85, 87)] == [92.25, 95.69]
    for n in (5, 10, 20, 50, 100, 1000):
        assert outside(posts(n))-inside(posts(n)) == F(100, n)*(120-20) == F(10000, n)
        assert abs(sum(b-a for a, b in pieces(stairs, n))-100) < 1e-9
    up = [int(nose(x)+.5) for x in range(0, 101, 10)]
    assert up == [20, 27, 45, 70, 95, 113, 120, 116, 103, 81, 50]
    d = [b-a for a, b in pairwise(up)]
    assert d == [7, 18, 25, 25, 18, 7, -4, -13, -22, -31] and (sum(d[:6]), -sum(d[6:])) == (100, 70)
    for n, doubt in ((5, 3400), (10, 1700), (20, 850), (100, 170)):
        assert abs(sum(b-a for a, b in pieces(nose, n, 60))*100/n-doubt) < 1e-6
    assert sum(b-a for a, b in pieces(nose, 7)) < 170-1 and all(60 % (100/n) == 0 for n in (5, 10, 20))
    assert F(6000, 600) == 10 and F(6000, 601) < 10                                           # puzzle 1
    assert [handbook_steps(F(p, 60)) for p in (60, 31, 30, 21, 20, 0)] == [1, 1, F(1, 2), F(1, 2), F(1, 3), 0]
    for n in (10, 24, 100):                                                                   # puzzle 2
        assert sum((handbook_steps(F(k+1, n))-handbook_steps(F(k, n)))/n for k in range(n)) == F(1, n)
    print('ok')
