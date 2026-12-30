"""The numbers of N1 4.5: the swings of the gate, two gates that do not come to rest, and sin 1."""
from fractions import Fraction as F
from math import factorial, log, sin


def swing(n):
    return F((-1) ** (n + 1), n)


def place(n):
    return sum((swing(k) for k in range(1, n + 1)), F(0))


def fast(n):
    return sum((-1) ** (k + 1) / k for k in range(1, n + 1))


def long_swing(n):
    """Swings that shrink to 1 metre and not to 0."""
    return (-1) ** (n + 1) * (1 + 1 / n)


def drift(n):
    """Out by 1, 1/2, 1/3, ... and back by 1, 1/4, 1/9, ..."""
    k = (n + 1) // 2
    return 1 / k if n % 2 else -1 / k ** 2


def places(item, n):
    total, out = 0.0, []
    for k in range(1, n + 1):
        total += item(k)
        out.append(total)
    return out


REST = log(2)
PLACES = [float(place(n)) for n in range(1, 21)]

if __name__ == '__main__':
    assert [str(place(n)) for n in (1, 2, 3, 4)] == ['1', '1/2', '5/6', '7/12']
    assert [f'{v:.3f}' for v in PLACES[:6]] == ['1.000', '0.500', '0.833', '0.583', '0.783', '0.617']
    assert f'{REST:.6f}' == '0.693147'
    for n in range(1, 40):
        low, high = sorted((place(n), place(n + 1)))
        assert high - low == F(1, n + 1) and all(low <= place(m) <= high for m in range(n, n + 30))
        assert low < REST < high
    assert [f'{fast(n):.6f}' for n in (9, 99, 999, 9999)] == ['0.745635', '0.698172', '0.693647', '0.693197']
    assert [f'{fast(n) - REST:.6f}' for n in (9, 99, 999, 9999)] == ['0.052488', '0.005025', '0.000500', '0.000050']
    assert [f'{(fast(n) + fast(n + 1)) / 2:.6f}' for n in (9, 99)] == ['0.695635', '0.693172']
    assert round(1000 * ((fast(9) + fast(10)) / 2 - REST), 1) == 2.5 and round(1e6 * ((fast(99) + fast(100)) / 2 - REST)) == 25
    # the two gates that do not rest
    p = places(long_swing, 2001)
    assert [f'{v:.3f}' for v in p[:4]] == ['2.000', '0.500', '1.833', '0.583'] and abs(p[2000] - p[1999] - 1) < .001
    d = places(drift, 2000)
    assert [f'{v:.3f}' for v in d[:6]] == ['1.000', '0.000', '0.500', '0.250', '0.583', '0.472']
    assert d[199] > 3.5 and d[1999] > 5.8 and f'{d[19]:.3f}' == '1.379' and f'{d[1999]:.3f}' == '5.842'
    # sin 1
    s = sum(F((-1) ** k, factorial(2 * k + 1)) for k in range(4))
    assert f'{float(s):.7f}' == '0.8414683' and f'{sin(1):.7f}' == '0.8414710' and 0 < sin(1) - s < F(1, factorial(9))
    assert factorial(9) == 362880 and [factorial(k) for k in (3, 5, 7)] == [6, 120, 5040]
    # answers: 1 - 1/4 + 1/9 - ...
    q = [float(sum(F((-1) ** (k + 1), k * k) for k in range(1, n + 1))) for n in range(1, 11)]
    assert [f'{v:.3f}' for v in q[:4]] == ['1.000', '0.750', '0.861', '0.799'] and F(1, 100) == F(1, 10 ** 2)
    print('ok')
