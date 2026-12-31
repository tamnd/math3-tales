"""The numbers of N1 15.5: the side of a square carpet, labels of a power, and two square roots."""
from fractions import Fraction as F
from math import sqrt


def labels(a, count):
    """The labels of (1 + x)^a, by the rule c_(n+1) = c_n (a - n)/(n + 1)."""
    c = [F(1)]
    for n in range(count - 1):
        c.append(c[-1] * (F(a) - n) / (n + 1))
    return c


def side(x, last, a=F(1, 2)):
    return sum(c * F(x) ** n for n, c in enumerate(labels(a, last + 1)))


def times(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


HALF = labels(F(1, 2), 40)
SEWN = [(n, side(F(1, 5), n), side(F(1, 5), n) ** 2) for n in range(5)]


if __name__ == '__main__':
    assert HALF[:6] == [1, F(1, 2), F(-1, 8), F(1, 16), F(-5, 128), F(7, 256)]
    assert labels(3, 6) == [1, 3, 3, 1, 0, 0] and labels(-1, 5) == [1, -1, 1, -1, 1]
    assert labels(F(-1, 2), 4) == [1, F(-1, 2), F(3, 8), F(-5, 16)] and labels(F(1, 3), 4) == [1, F(1, 3), F(-1, 9), F(5, 81)]
    assert [f'{float(s):.6f} {float(q):.6f}' for _, s, q in SEWN] == [
        '1.000000 1.000000', '1.100000 1.210000', '1.095000 1.199025', '1.095500 1.200120', '1.095438 1.199983']
    assert f'{sqrt(1.2):.6f}' == '1.095445'
    # what the sewing leaves over: the square of the first labels
    assert times(HALF[:2], HALF[:2]) == [1, 1, F(1, 4)]
    assert times(HALF[:3], HALF[:3]) == [1, 1, 0, F(-1, 8), F(1, 64)]
    assert times(HALF[:4], HALF[:4])[:5] == [1, 1, 0, 0, F(5, 64)]
    assert times(HALF, HALF)[:40] == [1, 1] + [0] * 38
    assert times(times(labels(F(1, 3), 20), labels(F(1, 3), 20)), labels(F(1, 3), 20))[:20] == [1, 1] + [0] * 18
    # the table of the slope lamp
    down = [(n + 1) * HALF[n + 1] for n in range(4)]
    both = [p + q for p, q in zip(down, [0, *down], strict=False)]
    assert down == [F(1, 2), F(-1, 4), F(3, 16), F(-5, 32)] and both == [F(1, 2), F(1, 4), F(-1, 16), F(1, 32)]
    # (n+1) c_(n+1) + n c_n = c_n / 2
    assert all((n + 1) * HALF[n + 1] + n * HALF[n] == HALF[n] / 2 for n in range(39))
    # the ratio of two shares at the size x: |1/2 - n|/(n + 1) < 1 and it goes to 1
    assert all(abs(HALF[n + 1] / HALF[n]) < 1 for n in range(39)) and abs(HALF[39] / HALF[38]) > F(24, 25)
    # roots
    assert [f'{1.4 * float(side(F(1, 49), n)):.8f}' for n in (1, 2, 3, 4)] == ['1.41428571', '1.41421283', '1.41421357', '1.41421356']
    e = [abs(1.4 * float(side(F(1, 49), n)) - sqrt(2)) for n in (1, 2, 3, 4)]
    assert [f'{v:.1e}' for v in e] == ['7.2e-05', '7.3e-07', '9.4e-09', '1.3e-10']
    assert [f'{3 * float(side(F(1, 9), n)):.6f}' for n in (0, 1, 2, 3, 4)] == ['3.000000', '3.166667', '3.162037', '3.162294', '3.162276']
    assert f'{sqrt(10):.6f}' == '3.162278'
    assert [f'{float(side(9, n)):.1f}' for n in (0, 1, 2, 3, 4)] == ['1.0', '5.5', '-4.6', '40.9', '-215.4']
    assert f'{sqrt(1.5):.4f}' == '1.2247' and F(5, 4) ** 3 * F(128, 125) == 2 and F(128, 125) == 1 + F(3, 125)
    assert f'{1.25 * float(side(F(3, 125), 2, F(1, 3))):.5f}' == '1.25992' and f'{2 ** (1 / 3):.5f}' == '1.25992'
    print('ok')
