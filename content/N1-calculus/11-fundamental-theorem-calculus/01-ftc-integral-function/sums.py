"""The numbers of tale 11.1: the river of nine days, the table of the first four, the time for an error, and another start."""
import os
import sys
from fractions import Fraction as F
from math import sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from archive import amount, area, flow

# until the end of day x: the height at the left, at the right, the mean, the amount
TABLE = [(x, flow(0), flow(x), (flow(0) + flow(x)) / 2, amount(x)) for x in (1, 2, 3, 4)]
BOUND = 3  # the flow is never larger, in either direction
ERROR = F(1, 100)
TIME = ERROR / BOUND  # days
LATER = [amount(x) for x in range(4, 10)]
FIFTEEN = 10 - 2 * sqrt(2)  # the first time at which 15 million have gone by

if __name__ == '__main__':
    assert 11.5 < 1e6 / 86400 < 11.6
    assert TABLE == [(1, 1, F(3, 2), F(5, 4), F(5, 4)), (2, 1, 2, F(3, 2), 3), (3, 1, F(5, 2), F(7, 4), F(21, 4)), (4, 1, 3, 2, 8)]
    assert all(x * mean == whole for x, _, _, mean, whole in TABLE)
    assert float(amount(F(5, 2))) == 4.0625
    assert LATER == [8, F(43, 4), 13, F(59, 4), 16, 15]
    # the formulas are the sums of the strips
    for k in range(37):
        x = k / 4
        whole = area(flow, 0, min(x, 8)) - max(0, x - 8)
        assert abs(whole - float(amount(F(x)))) < 1e-5, x
    # the amount changes by at most 3 times the time
    places = [F(k, 20) for k in range(181)]
    assert all(abs(flow(t)) <= BOUND for t in places)
    assert all(abs(amount(x) - amount(y)) <= BOUND * abs(x - y) for x in places for y in places)
    assert abs(float(TIME) * 24 * 60 - 4.8) < 1e-9
    # another start: from day 2 on
    assert amount(2) == 3 and amount(8) - amount(2) == 13
    # the questions
    assert abs(float(amount(F(FIFTEEN))) - 15) < 1e-9 and 7.17 < FIFTEEN < 7.18 and amount(9) == 15
    sign = [(k - 100) / 100 for k in range(201)]
    assert all(abs((abs(x) - 1) - (-(x + 1) if x < 0 else -1 + x)) < 1e-12 for x in sign)
    print('ok')
