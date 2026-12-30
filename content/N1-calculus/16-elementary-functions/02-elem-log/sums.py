"""Every number of N1 16.2 that a reader can check: the minutes of the orders, the strips under 1/t and the equal areas."""
from math import e, exp, log

ORDERS = (1, 2, 3, 6, 100, 1_000_000)
STRIPS = (2, 10, 100, 1000)


def boards(a, b, n):
    """The sums of n strips below and above the curve 1/t from a to b."""
    w = (b - a) / n
    return sum(w / (a + (k + 1) * w) for k in range(n)), sum(w / (a + k * w) for k in range(n))


ROWS = [(n, *boards(1, 2, n)) for n in STRIPS]

if __name__ == '__main__':
    assert [round(log(v), 3) for v in ORDERS] == [0, .693, 1.099, 1.792, 4.605, 13.816] and log(e) == 1
    assert round(4 + 36 / 60, 1) == 4.6 and round((log(100) - 4) * 60) == 36 and round((log(2)) * 60) == 42
    assert round(exp(.693) * exp(1.099), 1) == 6 and round(log(6), 6) == 1.791759 and round(log(2), 6) == .693147 and round(log(3), 6) == 1.098612
    assert round(log(10), 3) == 2.303 and round(6 * 2.303, 1) == 13.8 and round(log(.001), 2) == -6.91 and round(log(.5), 3) == -.693
    print(ROWS)
    assert [(round(a, 4), round(b, 4)) for _, a, b in ROWS] == [(.5833, .8333), (.6688, .7188), (.6907, .6957), (.6929, .6934)]
    assert all(a < log(2) < b and abs(b - a - .5 / n) < 1e-9 for n, a, b in ROWS)
    # the first of ten strips: from 1 litre to 1.1 litres
    assert round(.1 / 1.1, 4) == .0909 and round(log(1.1), 4) == .0953
    # equal areas
    for a in (1, 2, 4, 512):
        lo, hi = boards(a, 2 * a, 1000)
        assert abs(lo - ROWS[3][1]) < 1e-12 and abs(hi - ROWS[3][2]) < 1e-12
    assert 1e6 < 2**20 < 1.05e6 and 20 * 42 / 60 == 14 and round(100 * log(2)) == 69
    # the questions
    whole = sum(1 / k for k in range(1, 1001))
    assert round(whole, 2) == 7.49 and round(log(1001), 2) == 6.91 and log(1001) < whole < 1 + log(1000)
    assert round(log(12), 3) == 2.485 and round(2 * log(2) + log(3), 6) == round(log(12), 6) and round(log(1.5), 3) == .405
    assert all(log(x / 50) <= x / 50 - 1 for x in range(1, 500))
