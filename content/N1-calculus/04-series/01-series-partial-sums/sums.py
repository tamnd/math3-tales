"""Every number of N1 4.1: Lummane's walks, the geometric series, recurring decimals, the winter rule and the cat."""
from fractions import Fraction as F

ROAD = 1024                                      # metres from the inn to the bridge
WALK = [F(ROAD, 2**n) for n in range(1, 21)]     # what Lummane walks on day 1, 2, 3, ...
SOFAR = [sum(WALK[:n]) for n in range(1, 21)]    # the partial sums in metres
MISSING = [ROAD - s for s in SOFAR]
THIRDS = [sum(F(1, 3**k) for k in range(n + 1)) for n in range(5)]   # 1, 1 + 1/3, ...
PILLS = [sum(F(200, 2**k) for k in range(n)) for n in range(1, 9)]   # mg in the blood after the pill of day n
WINTER = [F(1, n * (n + 1)) for n in range(1, 11)]
CAT = [sum((-1)**k for k in range(n)) for n in range(1, 11)]         # cats in the room: 1, 0, 1, 0


def geometric(r, n):
    """1 + r + ... + r^n by the rule of the two lines."""
    return (1 - r**(n + 1)) / (1 - r)


def first_day(near):
    """The first day on which less than `near` metres are missing."""
    return next(n for n in range(1, 60) if F(ROAD, 2**n) < near)


if __name__ == '__main__':
    assert WALK[:5] == [512, 256, 128, 64, 32] and WALK[9] == 1
    assert SOFAR[:4] == [512, 768, 896, 960] and SOFAR[9] == 1023
    assert all(MISSING[n] == WALK[n] for n in range(20))
    assert all(s == ROAD * (1 - F(1, 2**(n + 1))) for n, s in enumerate(SOFAR))
    assert [first_day(F(x)) for x in (100, 10, F(1, 100), F(1, 1000))] == [4, 7, 17, 20]
    assert PILLS[7] == F(3984375, 10000)
    assert 1 / F(9, 10) > F(11, 10) and all(F(11, 10)**n >= 1 + F(n, 10) and F(9, 10)**n * (1 + F(n, 10)) <= 1 for n in range(200))
    assert MISSING[3] == 64 and MISSING[6] == 8 and 0.0078 < MISSING[16] < 0.0079 and 0.00097 < MISSING[19] < 0.00098
    # one road = 1
    assert [sum(F(1, 2**k) for k in range(1, n + 1)) for n in (1, 2, 3, 4)] == [F(1, 2), F(3, 4), F(7, 8), F(15, 16)]
    # the two lines
    assert THIRDS == [1, F(4, 3), F(13, 9), F(40, 27), F(121, 81)]
    assert THIRDS[3] - THIRDS[3] / 3 == 1 - F(1, 81) and 1 / (1 - F(1, 3)) == F(3, 2)
    for r in (F(1, 2), F(1, 3), F(-2, 3), F(9, 10), F(2), F(-3)):
        for n in range(12):
            assert geometric(r, n) == sum(r**k for k in range(n + 1))
    assert [geometric(F(2), n) for n in range(4)] == [1, 3, 7, 15] and 1 / (1 - F(2)) == -1
    # the pills
    assert PILLS[:5] == [200, 300, 350, 375, F(775, 2)] and PILLS[7] == 398.4375 and 200 / (1 - F(1, 2)) == 400
    assert all(PILLS[n + 1] == PILLS[n] / 2 + 200 for n in range(7))
    # recurring decimals
    assert F(36, 100) / (1 - F(1, 100)) == F(4, 11) and F(9, 10) / (1 - F(1, 10)) == 1 and round(4 / 11, 6) == 0.363636
    assert 1 - sum(F(9, 10**k) for k in range(1, 6)) == F(1, 10**5)
    # the winter rule
    assert WINTER[:4] == [F(1, 2), F(1, 6), F(1, 12), F(1, 20)]
    assert all(w == F(1, n) - F(1, n + 1) for n, w in enumerate(WINTER, 1))
    assert sum(WINTER) == F(10, 11) and round(ROAD / 11) == 93
    # the cat
    assert CAT[:6] == [1, 0, 1, 0, 1, 0]
    # what is left of the walk after three days, and the questions
    assert 1 - F(7, 8) == F(1, 8)
    assert F(3, 4) / (1 - F(1, 4)) == 1 and [1 - F(1, 4**n) for n in (1, 2, 3)] == [F(3, 4), F(15, 16), F(63, 64)]
    assert F(10) / (1 - F(1, 5)) == F(25, 2)
    print('ok')
