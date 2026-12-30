"""Every number of N1 14.5 that a reader can check: the combed hill, its budget, its weight, and the layers x**k."""
from fractions import Fraction as F
from math import pi, sin


def budget(k):
    """The largest thickness of layer k in centimetres."""
    return F(10, k * k)


def hill(n, x):
    """The height after n layers in centimetres, x in metres."""
    return sum(10 / k**2 * sin(2 * pi * k * x) for k in range(1, n + 1))


def spent(n):
    return sum(budget(k) for k in range(1, n + 1))


if __name__ == '__main__':
    assert [round(float(budget(k)), 2) for k in (1, 2, 3, 10)] == [10, 2.5, 1.11, .1]
    # each budget entry is less than 10/(k-1) - 10/k, so the rest after n layers is less than 10/n
    assert all(budget(k) < F(10, k - 1) - F(10, k) for k in range(2, 500))
    total = 10 * pi * pi / 6
    assert round(total, 2) == 16.45
    assert [round(float(spent(n)), 2) for n in (1, 5, 10, 100)] == [10, 14.64, 15.5, 16.35]
    assert all(total - float(spent(n)) < 10 / n for n in (1, 5, 10, 100, 1000))
    assert [[round(hill(n, x), 2) for x in (.1, .25, .4)] for n in (1, 5, 10, 100)] == [
        [5.88, 10, 5.88], [9.68, 9.29, 4.19], [9.1, 9.21, 4.23], [9.24, 9.16, 4.25]]
    late = [hill(1500, k / 200) for k in range(201)]
    for n in (1, 5, 10, 100):
        assert max(abs(hill(n, k / 200) - late[k]) for k in range(201)) < 10 / n
    # weight of the left half: 10/(pi k**3) kilograms for odd k, 0 for even k
    w = [10 / (pi * k**3) for k in (1, 3, 5, 7)]
    assert [round(x, 3) for x in w] == [3.183, .118, .025, .009] and round(sum(10 / (pi * k**3) for k in range(1, 2001, 2)), 2) == 3.35
    # slopes: 2 pi k * 10/k**2 = 20 pi / k
    assert round(20 * pi, 1) == 62.8 and sum(F(1, k) for k in range(1, 5)) > 2
    # the layers x**k
    assert [1 / (1 - F(x, 100)) for x in (50, 90, 99)] == [2, 10, 100]
    assert sum(F(9, 10)**k for k in range(400)) < 10
    # flat layers: rest after n layers is at most 1/(n+1)
    full = sum(F((-1)**(k + 1), k) for k in range(1, 400))
    assert all(abs(full - sum(F((-1)**(k + 1), k) for k in range(1, n + 1))) <= F(1, n + 1) for n in range(1, 60))
    # the questions
    assert sum(F(3, 2**k) for k in range(1, 40)) < 3
    print('ok')
