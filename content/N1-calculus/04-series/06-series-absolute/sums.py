"""Every number of N1 4.6: the bill of the gate in the order of Alice and in the order of Oliver, the two purses, and the total that Oliver orders."""
from fractions import Fraction as F
from itertools import accumulate, count, islice
from math import isclose, log, pi


def alice(n):
    """The first n slips in the order of the swings: +1, -1/2, +1/3, ..."""
    return [F((-1) ** (k + 1), k) for k in range(1, n + 1)]


def oliver_():
    """One charge, and then two refunds."""
    for k in count(1):
        yield from (F(1, 2 * k - 1), F(-1, 4 * k - 2), F(-1, 4 * k))


def oliver(n):
    return list(islice(oliver_(), n))


def totals(slips):
    return list(accumulate(slips))


def ordered(goal, n):
    """The rule of Oliver: a charge while the total is not above the goal, else a refund."""
    total, up, down, row = 0.0, 1, 2, []
    for _ in range(n):
        if total <= goal:
            slip, up = 1 / up, up + 2
        else:
            slip, down = -1 / down, down + 2
        total += slip
        row.append((slip, total))
    return row


def show(x, d=3):
    return f'{float(x):.{d}f}'


if __name__ == '__main__':
    A, O = totals(alice(3000)[:300]), totals(oliver(300))
    a = totals([float(x) for x in alice(300000)])
    o = totals([float(x) for x in oliver(300000)])
    assert [show(a[n - 1]) for n in (3, 30, 300, 3000)] == ['0.833', '0.677', '0.691', '0.693']
    assert [show(o[n - 1]) for n in (3, 30, 300, 3000)] == ['0.250', '0.334', '0.345', '0.346']
    assert show(log(2)) == '0.693' and show(log(2) / 2) == '0.347' and abs(o[-1] - log(2) / 2) < 1e-4
    assert [str(x) for x in oliver(9)] == ['1', '-1/2', '-1/4', '1/3', '-1/6', '-1/8', '1/5', '-1/10', '-1/12']
    assert all(O[3 * m - 1] == A[2 * m - 1] / 2 for m in range(1, 101))               # the scissors
    assert [F(1) - F(1, 2), F(1, 3) - F(1, 6), F(1, 5) - F(1, 10)] == [F(1, 2), F(1, 6), F(1, 10)]
    first = oliver(3000)
    assert len(set(first)) == 3000 and set(alice(1000)) <= set(first)                 # each slip once, and none is lost
    assert sum(x > 0 for x in alice(300)) == 150 and sum(x > 0 for x in first[:300]) == 100
    # the purses
    plus = lambda n: sum(1 / k for k in range(1, 2 * n, 2))
    minus = lambda n: sum(1 / k for k in range(2, 2 * n + 1, 2))
    assert [show(plus(n), 2) for n in (10, 1000, 100000)] == ['2.13', '4.44', '6.74']
    assert [show(minus(n), 2) for n in (10, 1000, 100000)] == ['1.46', '3.74', '6.05']
    assert all(F(1, 2 * k - 1) > F(1, 2 * k) for k in range(1, 100))
    p2 = lambda n: sum(1 / k ** 2 for k in range(1, 2 * n, 2))
    m2 = lambda n: sum(1 / k ** 2 for k in range(2, 2 * n + 1, 2))
    assert [show(p2(n)) for n in (10, 1000, 100000)] == ['1.209', '1.233', '1.234']
    assert [show(m2(n)) for n in (10, 1000, 100000)] == ['0.387', '0.411', '0.411']
    assert isclose(pi ** 2 / 8 - pi ** 2 / 24, pi ** 2 / 12) and show(pi ** 2 / 12) == '0.822'
    assert [show(x, 4) for x in (pi ** 2 / 8, pi ** 2 / 24, pi ** 2 / 12)] == ['1.2337', '0.4112', '0.8225']
    sq = 0.0
    for k in range(1, 100000):                                                        # two charges and then two refunds, with squares
        sq += 1 / (4 * k - 3) ** 2 + 1 / (4 * k - 1) ** 2 - 1 / (4 * k - 2) ** 2 - 1 / (4 * k) ** 2
    assert show(sq) == '0.822'
    old, new = [F(1, k * k) for k in (1, 3, 5, 7, 9)], [F(1, 81), F(1), F(1, 25), F(1, 9)]
    assert set(new) < set(old) and sum(new) < sum(old) < 1.2337
    # the total 2
    row = ordered(2, 200000)
    up = [i for i, (s, _) in enumerate(row, 1) if s < 0]
    assert up[0] == 9 and show(row[7][1]) == '2.022' and isclose(row[7][0], 1 / 15) and show(row[8][1]) == '1.522'
    assert up[1] == 23 and show(row[21][1]) == '2.004' and isclose(row[21][0], 1 / 41) and show(row[22][1]) == '1.754'
    print(up[:5], [show(row[n - 1][1], 4) for n in up[:5]], [show(row[n - 2][1], 4) for n in up[:5]])
    assert max(abs(t - 2) for _, t in row[10000:]) < .002, max(abs(t - 2) for _, t in row[10000:])
    zero = ordered(0, 11)
    assert [show(t) for _, t in zero[:6]] == ['1.000', '0.500', '0.250', '0.083', '-0.042', '0.292']
    # the brackets
    assert sum((1 - 1) for _ in range(50)) == 0 and 1 + sum((-1 + 1) for _ in range(50)) == 1
    # a powers bill for the questions
    assert sum(F(1, 2 ** k) for k in range(0, 60, 2)) < F(4, 3) and isclose(4 / 3 - 2 / 3, 2 / 3)
    print('ok')
