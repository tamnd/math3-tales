"""The numbers of N1 3.4: the lock with the coin, the lock that sleeps, and the forks."""
from fractions import Fraction as F
from math import log


def toss(n):
    """The coin of the tale: 1 for heads, -1 for tails."""
    told = {1: 1, 2: -1, 3: -1, 4: 1, 5: -1, 6: -1, 117: 1, 118: -1, 119: 1, 142: -1, 143: 1}
    return told.get(n, 1 if (n**3 + 7*n*n + 6*n) % 17 % 2 else -1)


marks, s = [None], 0.0
for n in range(1, 20001):
    s += toss(n)/n**2
    marks.append(s)
assert [toss(n) for n in (1, 2, 3, 4, 5, 6, 117, 118)] == [1, -1, -1, 1, -1, -1, 1, -1]
assert [f'{marks[n]:.3f}' for n in (1, 2, 3, 4, 5, 6, 117, 118)] == ['1.000', '0.750', '0.639', '0.701', '0.661', '0.634', '0.650', '0.650']


def spread(n):
    return max(marks[n:]) - min(marks[n:])


assert spread(15) < .02 < spread(14)                       # the fork leaves one centimetre above and one below
for n in range(2, 400):                                    # the sum of Oliver
    assert F(1, n*n) < F(1, n-1) - F(1, n)
for n in (142, 1000, 10000):
    rest = sum(1/k**2 for k in range(n+1, 400001))
    assert rest < 1/n
assert 1/142 < .0071 and 1/1000 == .001 and 1/10000 == .0001
assert .0082 < 1/11**2 < .0083                             # the fork of Saturday night: eight millimetres

# the lock that sleeps
sleep = [F(4) - F(2, 2**k) for k in range(8)]
assert [f'{float(x):.3f}' for x in sleep] == ['2.000', '3.000', '3.500', '3.750', '3.875', '3.938', '3.969', '3.984']
assert sleep[7] - sleep[6] == F(1, 64) == 4 - sleep[7]     # one and a half centimetres, and as much is still to come
assert .01 < 1/64 < .02 and 128 - 64 == 64 and 118 - 64 == 54 and 104 - 64 == 40
start, hour = 12, lambda n: ((12 + n - 1) // 24, (12 + n - 1) % 24)    # the day after Saturday, and the hour
assert hour(118) == (5, 9) and hour(128) == (5, 19) and hour(142) == (6, 9) and hour(64) == (3, 3)

# the hill: twice as late is half a metre further
h = [0.0]
for n in range(1, 4001): h.append(h[-1] + 1/n)
assert all(h[2*n] - h[n] >= .5 for n in range(1, 2001))
assert all(sum(F(3)*F(1, 2)**k for k in range(n, n+60)) < F(3)*F(1, 2)**n/(1-F(1, 2)) for n in range(5))
assert sum(F(1, 2**k) for k in range(1, 60)) < 1
assert abs(sum((-1)**(k+1)/k for k in range(1, 200001)) - log(2)) < 1e-5
