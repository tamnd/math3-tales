"""The numbers of N1 10.3: a fence for each doubt, and the numbers that fall out."""
import runpy
from fractions import Fraction as F
from pathlib import Path

_m = runpy.run_path(str(Path(__file__).parent.parent/'01-ri-area'/'sums.py'), run_name='meadow')
inside, outside, river, posts, TRUE, PRICE = (_m[k] for k in ('inside', 'outside', 'river', 'posts', 'TRUE', 'PRICE'))

YARD = [F(5000), F(5300), F(5350), F(5330), F(5333), TRUE]          # the six numbers of the play


def low(n):
    """The short way of the grandmother, with n equal strips."""
    return TRUE-F(5000, n)+F(5000, 3*n*n)


def high(n):
    return TRUE+F(5000, n)+F(5000, 3*n*n)


def stays(x, n):
    return low(n) <= x <= high(n)


if __name__ == '__main__':
    for n in (1, 2, 4, 5, 10, 20, 75, 76, 100, 1000):
        assert (low(n), high(n)) == (inside(posts(n)), outside(posts(n))) and high(n)-low(n) == F(10000, n)
    assert [10000//n for n in (4, 5, 10, 20)] == [2500, 2000, 1000, 500]
    assert [float(river(x)) for x in (63, 18, 36, 54, 72, 81)] == [59.69, 23.24, 32.96, 49.16, 71.84, 85.61]
    assert (low(100), high(100), low(1000), high(1000)) == (5283.5, 5383.5, F('5328.335'), F('5338.335'))
    assert (float(low(10000)), float(high(10000))) == (5332.83335, 5333.83335)
    assert all(stays(5350, n) for n in (10, 100)) and not stays(5350, 1000) and round(5350-float(high(1000))) == 12
    assert not stays(5300, 1000) and stays(5330, 1000) and not stays(5330, 10000) and stays(5333, 10000) and stays(5333.5, 10000)
    assert (low(100)+high(100))/2 == 5333.5 and TRUE*PRICE == 160
    assert round(float(high(75)), 2) == 5400.30 and round(float(high(76)), 2) == 5399.41 and stays(5400.2, 75)
    first = [next(n for n in range(1, 20000) if not stays(x, n)) for x in YARD[:-1]]
    assert first == [15, 150, 301, 1500, 15000]
    assert all(stays(TRUE, n) for n in range(1, 2000)) and stays(TRUE, 10**9)
    print('ok')
