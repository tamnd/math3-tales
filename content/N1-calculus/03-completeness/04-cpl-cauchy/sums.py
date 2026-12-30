"""The numbers of N1 3.4: a lock that gives and takes, a lock with small steps, forks, and lock one again."""
from fractions import Fraction as F
from itertools import accumulate
from math import log, pi

SWING = list(accumulate(F((-1) ** (n + 1), n) for n in range(1, 401)))     # SWING[n - 1] is the mark after bell n
CREEP = list(accumulate(F(1, n) for n in range(1, 401)))
SQUARES = list(accumulate(F(1, n * n) for n in range(1, 401)))


def swing(n):
    return SWING[n - 1]


def creep(n):
    return CREEP[n - 1] if n <= 400 else sum(1 / k for k in range(1, n + 1))


if __name__ == '__main__':
    assert [f'{float(swing(n)):.3f}' for n in (1, 2, 3, 4, 5, 6, 10, 11)] == ['1.000', '0.500', '0.833', '0.583', '0.783', '0.617', '0.646', '0.737']
    assert f'{float(swing(10)):.4f}' == '0.6456' and f'{float(swing(11)):.4f}' == '0.7365'
    # from bell N on all marks lie between the marks N and N + 1, whose distance is 1/(N + 1)
    for n in range(1, 200):
        a, b = sorted((swing(n), swing(n + 1)))
        assert b - a == F(1, n + 1) and all(a <= v <= b for v in SWING[n - 1:])
    assert F(1, 11) < F(1, 10) and 0.090 < 1 / 11 < 0.091 and F(1, 101) < F(1, 100)
    assert abs(float(swing(400)) - log(2)) < 0.002 and f'{log(2):.3f}' == '0.693'
    late = float(sum(F((-1) ** (n + 1), n) for n in range(1, 1001)))
    assert f'{late:.4f}' == '0.6926' and f'{late + 1 / 1001:.4f}' == '0.6936' and late < log(2) < late + 1 / 1001
    # lock nine: from bell n to bell 2n at least half a metre
    for n in range(1, 200):
        assert creep(2 * n) - creep(n) >= F(1, 2) and all(F(1, k) >= F(1, 2 * n) for k in range(n + 1, 2 * n + 1))
    assert [f'{float(creep(2 * n) - creep(n)):.3f}' for n in (1, 10, 20, 100)] == ['0.500', '0.669', '0.681', '0.691']
    assert f'{creep(2000) - creep(1000):.3f}' == '0.693'
    assert creep(12366) < 10 < creep(12367) and 12367 // 24 == 515
    # lock one: from bell n on less than 1/n more
    for n in (1, 2, 10, 50):
        assert all(0 < SQUARES[m - 1] - SQUARES[n - 1] < F(1, n) - F(1, m) for m in range(n + 1, 401))
    assert f'{float(SQUARES[9]):.4f}' == '1.5498' and 1.549 < SQUARES[9] < pi ** 2 / 6 < SQUARES[9] + F(1, 10) < 1.650
    assert f'{pi ** 2 / 6:.4f}' == '1.6449'
    # the cloth: fractions, near to each other
    x, cloth = F(2), [F(2)]
    for _ in range(4):
        x = (x + 2 / x) / 2
        cloth.append(x)
    assert cloth[:4] == [2, F(3, 2), F(17, 12), F(577, 408)] and all(v * v != 2 for v in cloth) and cloth[2] - cloth[3] < F(1, 400)
    assert all(cloth[k] > cloth[k + 1] and cloth[k] ** 2 > 2 for k in range(4))
    assert F(1, 16) + F(1, 32) + F(1, 64) + F(1, 128) + F(1, 128) == F(1, 8)
    assert all((1 - r) * sum(r ** j for j in range(k + 1)) == 1 - r ** (k + 1) for r in (F(1, 2), F(1, 3)) for k in range(9))
    # the questions: 1/n, and steps of 1/3, 1/9, ...
    assert all(abs(F(1, m) - F(1, n)) < F(1, 100) for n in range(100, 140) for m in range(100, 400))
    thirds = [1 + v for v in (F(0), *accumulate(F((-1) ** n, 3 ** n) for n in range(1, 40)))]
    limit = F(3, 4)
    assert abs(thirds[4] - limit) < F(1, 162) and F(1, 3 ** 5) / (1 - F(1, 3)) == F(1, 162)
    assert thirds[4] == F(61, 81) and abs(thirds[-1] - limit) < F(1, 10 ** 15)
    print('ok')
