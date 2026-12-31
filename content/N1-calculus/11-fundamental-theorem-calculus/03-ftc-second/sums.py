"""The numbers of tale 11.3: the counter, four days with their middle flows, boards and sheets, a shelf of antiderivatives, and the page with a gap."""
import os
import sys
from fractions import Fraction as F
from math import sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from archive import amount, area, flow

FIRST, LAST = 417, 510  # the counter at the start and at the end of March
READ = [FIRST + amount(x) for x in range(5)]
# day, reading before, reading after, difference, flow at noon
DAYS = [(d, READ[d - 1], READ[d], READ[d] - READ[d - 1], flow(F(2 * d - 1, 2))) for d in (1, 2, 3, 4)]
BOARDS, SHEETS = sum(flow(x) for x in range(4)), sum(flow(x) for x in range(1, 5))
# the shelf: f, G, from, to, the difference
SHELF = [(lambda x: 1, lambda x: x, 0, 3, 3), (lambda x: x, lambda x: x * x / 2, 0, 2, 2), (lambda x: x * x, lambda x: x**3 / 3, 0, 1, 1 / 3),
         (sqrt, lambda x: 2 / 3 * x * sqrt(x), 1, 4, 14 / 3), (lambda x: 1 / x**2, lambda x: -1 / x, 1, 2, 1 / 2)]

if __name__ == '__main__':
    assert LAST - FIRST == 93 == 1300 - 1207
    assert [float(r) for r in READ] == [417, 418.25, 420, 422.25, 425]
    assert all(diff == noon for *_, diff, noon in DAYS) and sum(d[3] for d in DAYS) == 8
    assert (BOARDS, SHEETS) == (7, 9)
    # each cutting into n equal pieces has 8 between its boards and its sheets, and the middle flows give 8 exactly
    for n in range(1, 60):
        h = F(4, n)
        low, high = sum(flow(k * h) for k in range(n)) * h, sum(flow(k * h + h) for k in range(n)) * h
        assert low < 8 < high and high - low == 2 * h
        assert sum(flow(k * h + h / 2) for k in range(n)) * h == 8
    for f, g, a, b, whole in SHELF:
        assert abs(g(b) - g(a) - whole) < 1e-9 and abs(area(f, a, b) - whole) < 1e-5
        for x in (a + .3, a + .7):
            assert abs((g(x + 1e-6) - g(x - 1e-6)) / 2e-6 - f(x)) < 1e-5
    assert -1 / 1 - (-1 / -1) == -2
    # questions
    assert (477 - 417) + (510 - 450) == 120 and 120 + (450 - 477) == 93
    assert abs(area(lambda x: x * x + 1, -1, 2) - 6) < 1e-5 and (F(8, 3) + 2) - (F(-1, 3) - 1) == 6
    assert abs(area(lambda x: 1 - 1 / x**2, 1, 2) - .5) < 1e-6
    print('ok')
