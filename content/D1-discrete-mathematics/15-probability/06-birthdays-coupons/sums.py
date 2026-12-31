"""The sums of D1 15.6: shared birthdays, waiting for one picture, and a full set."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod

TABLE = (10, 20, 22, 23, 30, 50)


def alone(n, days=365):
    """The chance that n guests have n different days."""
    return prod((F(days - i, days) for i in range(n)), start=F(1))


def shared(n, days=365):
    return 1 - alone(n, days)


def success(k, n=10, q=F(1, 10)):
    return comb(n, k) * q ** k * (1 - q) ** (n - k)


STAGES = [F(10, 10 - i) for i in range(10)]
FULL = sum(STAGES)


def full_set(n):
    return sum(F(n, i) for i in range(1, n + 1))


if __name__ == '__main__':
    # three guests and seven days, all 343 rows
    rows = list(product(range(7), repeat=3))
    apart = sum(len(set(r)) == 3 for r in rows)
    assert (len(rows), apart) == (343, 210) and F(apart, 343) == alone(3, 7) == F(6, 7) * F(5, 7) == F(30, 49)
    assert round(133 / 343, 3) == .388
    assert [round(float(shared(n)), 3) for n in TABLE] == [.117, .411, .476, .507, .706, .970]
    assert [comb(n, 2) for n in TABLE] == [45, 190, 231, 253, 435, 1225]
    assert min(n for n in range(1, 60) if shared(n) > F(1, 2)) == 23 and shared(365) < 1 and shared(366) == 1
    assert sum(range(23)) == 253 and round(253 / 365, 3) == .693 and round(23 / 365, 3) == .063
    assert round(float(1 - F(364, 365) ** 22), 3) == .059
    # days that do not weigh the same: more meetings, tried with three guests and seven days
    odd = [F(2, 10), F(2, 10), F(2, 10), F(1, 10), F(1, 10), F(1, 10), F(1, 10)]
    assert 1 - sum(prod(odd[d] for d in r) for r in rows if len(set(r)) == 3) > F(133, 343)
    # ten packets, all patterns of hits
    tally = [F(0)] * 11
    for bits in product((0, 1), repeat=10):
        k = sum(bits)
        tally[k] += F(1, 10) ** k * F(9, 10) ** (10 - k)
    assert tally == [success(k) for k in range(11)] and sum(tally) == 1 and sum(k * p for k, p in enumerate(tally)) == 1
    assert [round(float(p), 3) for p in tally[:4]] == [.349, .387, .194, .057] and round(float(sum(tally[4:])), 3) == .013
    assert round(.9 ** 13, 3) == .254
    # waiting: chance that packet k + 1 must be opened
    assert abs(sum(.9 ** k for k in range(400)) - 10) < 1e-12 and [round(.9 ** k, 2) for k in range(4)] == [1, .9, .81, .73]
    # the full set: the mean by a table of chances for 1..10 pictures in hand, up to 2000 packets
    have, mean = [0.0] * 11, 0.0
    have[0] = 1.0
    for _ in range(2000):
        mean += 1 - have[10]
        have = [have[i] * i / 10 + (have[i - 1] * (11 - i) / 10 if i else 0) for i in range(11)]
    assert abs(mean - float(FULL)) < 1e-9 and FULL == full_set(10) and round(float(FULL), 2) == 29.29
    assert round(float(sum(STAGES[:5])), 2) == 6.46 and round(float(sum(STAGES[5:])), 2) == 22.83
    assert round(float(shared(5, 10)), 3) == .698 and round(float(shared(4, 10)), 3) == .496
    assert round(float(full_set(365))) == 2365 and round(float(full_set(980))) == 7316 and round(float(full_set(6)), 1) == 14.7
    print('ok')
