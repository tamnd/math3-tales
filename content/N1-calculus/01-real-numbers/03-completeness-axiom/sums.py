"""The numbers of N1 1.3: the row of socks at 1/2, 2/3, 3/4 ... and the red socks before the gate."""
from fractions import Fraction as F

ROW = [F(n - 1, n) for n in range(1, 60)]  # 0, 1/2, 2/3 ...
STEPS = [(F(3, 10), F(3, 4)), (F(1, 10), F(10, 11)), (F(1, 1000), F(1001, 1002))]


def passes(step):
    """The first member of 1 - 1/n that is beyond 1 - step."""
    n = 1
    while F(n - 1, n) <= 1 - step:
        n += 1
    return F(n - 1, n)


def better(q):
    return (2 * q + 2) / (q + 2)


if __name__ == '__main__':
    assert all(passes(e) <= m for e, m in STEPS)
    assert passes(F(3, 10)) == F(3, 4) and passes(F(1, 10)) == F(10, 11) and passes(F(1, 1000)) == F(1000, 1001)
    assert all(m > 1 - e for e, m in STEPS)
    assert max(ROW) < 1 and all(1 - m == F(1, n) for n, m in enumerate(ROW, 1))
    assert F(10, 11) < 1 - F(1, 20) and 1 - F(1, 20) == F(19, 20)
    assert max([3, -1, 7, 2]) == 7 and min([3, -1, 7, 2]) == -1
    marks = [F(a, b) for b in range(1, 40) for a in range(1, 4 * b)]
    for q in marks:
        if q * q < 2:
            assert q < 2 and better(q) > q and better(q) ** 2 < 2
        else:
            assert better(q) < q and better(q) ** 2 > 2
    assert better(F(3, 2)) == F(10, 7) and better(F(10, 7)) == F(17, 12)
    # turning about 0: the lower end of a set is minus the upper end of the turned set
    s = [F(1, n) for n in range(1, 50)]
    assert min(s) == -max(-x for x in s) and all(x > 0 for x in s)
    print('ok')
