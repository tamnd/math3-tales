"""The numbers of tale 11.4: the map that grows on two sides, the disputed corners, the trade, and a strip that is pasted in one instant."""
import os
import sys
from fractions import Fraction as F
from math import comb

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from archive import area


def wide(t):
    return 1 + t


def high(t):
    return 1 + t * t / 2


def shares(n):
    """Two weeks in n steps: the strips at the right if they come first, if they come second, and the corners between."""
    h = F(2, n)
    first = sum(h * high(k * h) for k in range(n))
    second = sum(h * high(k * h + h) for k in range(n))
    return first, second, second - first


STEPS = {'week': 2, 'day': 14, 'hour': 336}
TABLE = {name: shares(n) for name, n in STEPS.items()}
RIGHT, TOP = F(10, 3), F(14, 3)

if __name__ == '__main__':
    assert wide(2) * high(F(2)) == 9 and wide(0) * high(0) == 1 and RIGHT + TOP == 8 and 2 * 3 + 3 * 2 - 2 * 2 == 8
    assert TABLE['week'] == (F(5, 2), F(9, 2), 2)
    for n in range(1, 60):
        h, (first, second, corner) = F(2, n), shares(n)
        top = sum(wide(k * h + h) * (high(k * h + h) - high(k * h)) for k in range(n))
        assert first + top == 8 and corner == 2 * h and first < RIGHT < second
    print({k: [round(float(x), 3) for x in v] for k, v in TABLE.items()})
    assert abs(area(high, 0, 2) - 10 / 3) < 1e-5 and abs(area(lambda t: wide(t) * t, 0, 2) - 14 / 3) < 1e-5
    # the trade: v = -(1 - x)^5/5 has the slope (1 - x)^4, and -(1 - x)^6/30 has the slope (1 - x)^5/5
    for x in (F(1, 5), F(2, 3)):
        for n, low in ((5, 5), (6, 30)):
            h = F(1, 10**7)
            slope = (-(1 - x - h)**n + (1 - x + h)**n) / (2 * h * low)
            assert abs(slope - (1 - x)**(n - 1) * n / low) < 1e-9
    parts = [F(1, 2), F(-4, 3), F(6, 4), F(-4, 5), F(1, 6)]
    assert sum(parts) == F(1, 30) and parts == [F((-1)**k * comb(4, k), k + 2) for k in range(5)]
    assert sum(F((-1)**k * comb(40, k), k + 2) for k in range(41)) == F(1, 1722) == F(1, 41 * 42)
    assert max(comb(40, k) for k in range(41)) == 137846528820
    assert abs(area(lambda x: 2 * x * x * (1 - x)**3, 0, 1) - 1 / 30) < 1e-6
    # the strip in one instant: the height 1 + t, the width 1 and from week 1 on 3
    assert 3 * 3 - 1 * 1 == 8 and 1 * 1 + 3 * 1 == 4 and 2 * 2 == 4
    # questions
    assert F(1, 4) - F(1, 5) == F(1, 20) and sum(F((-1)**k * comb(3, k), k + 2) for k in range(4)) == F(1, 20)
    assert abs(area(lambda x: x * (x - 1)**5, 1, 2) - 13 / 42) < 1e-5 and F(2, 6) - F(1, 42) == F(13, 42)
    print('ok')
