"""The numbers of N1 12.5. The figures use the same functions."""
from fractions import Fraction as Q
from math import exp, isclose, log, pi, sin

GAMMA = 0.5772156649


def stairs(n, p=1):
    """1 + 1/2^p + ... + 1/n^p"""
    return sum(1 / k ** p for k in range(1, n + 1))


def corner(k):
    """The corner of the step k above the curve 1/x."""
    return 1 / k - log((k + 1) / k)


def area(f, a, b, n=20000):
    h = (b - a) / n
    return h * sum(f(a + (k + .5) * h) for k in range(n))


if __name__ == '__main__':
    rows = [(1, .693, .5), (.5, .405, .333), (.333, .288, .25)]
    for k, row in enumerate(rows, 1):
        assert tuple(round(v, 3) for v in (1 / k, log((k + 1) / k), 1 / (k + 1))) == row
    # 1/k^2: the lower stairs stay below the slide
    assert all(stairs(n, 2) <= 1 + (1 - 1 / n) < 2 for n in range(2, 200))
    assert stairs(4, 2) == 1 + 1 / 4 + 1 / 9 + 1 / 16 and round(4 * pi ** 2 / 6, 2) == 6.58
    # 1/k: the upper stairs stay above the slide
    assert all(stairs(n) >= log(n + 1) for n in range(1, 200))
    # the corners
    assert [round(corner(k), 3) for k in (1, 2, 3)] == [.307, .095, .046]
    assert round(sum(corner(k) for k in range(1, 200000)), 3) == .577
    assert all(corner(k) < 1 / k - 1 / (k + 1) for k in range(1, 100))
    assert isclose(pi ** 2 / 6 - 1, .645, abs_tol=1e-3)
    # ten steps catch the sum
    ten = stairs(10, 2)
    assert round(ten, 5) == 1.54977 and round(ten + 1 / 11, 5) == 1.64068 and round(ten + 1 / 10, 5) == 1.64977
    assert round(pi ** 2 / 6, 5) == 1.64493 and ten + 1 / 11 < pi ** 2 / 6 < ten + 1 / 10
    assert Q(1, 10) - Q(1, 11) == Q(1, 110)
    assert (round(4 * (ten + 1 / 11), 3), round(4 * (ten + 1 / 10), 3), round(4 / 110, 3)) == (6.563, 6.599, .036)
    assert Q(4, 20 * 21) < Q(1, 100) < Q(4, 19 * 20)
    assert all(0 < 1 / k - log((k + 1) / k) for k in range(1, 500)) and all(log((n + 1) / n) < 1 / n for n in range(1, 500))
    assert pi ** 2 / 6 - stairs(99, 2) > .01 > pi ** 2 / 6 - stairs(100, 2)
    # the stairs of the neighbour
    for n, h, lg, d in ((10, 2.929, 2.303, .626), (100, 5.187, 4.605, .582), (1000, 7.485, 6.908, .578), (10000, 9.788, 9.210, .577)):
        assert (round(stairs(n), 3), round(log(n), 3), round(stairs(n) - log(n), 3)) == (h, lg, d)
    assert round(exp(10 - GAMMA)) == 12367 and stairs(12366) < 10 <= stairs(12367)
    assert round(exp(100 - GAMMA) / 1e43, 1) == 1.5
    # the waves
    assert isclose(area(lambda x: sin(pi * x) ** 2, 0, 3), 1.5, rel_tol=1e-6)
    # Think about it
    assert stairs(50, 3) + 1 / (2 * 51 ** 2) < 1.2020569 < stairs(50, 3) + 1 / (2 * 50 ** 2)
    assert round(stairs(3, 3), 3) == 1.162 and round(1 / 32, 3) == .031 and round(1 / 18, 3) == .056
    assert round(stairs(3, 3) + 1 / 32, 2) == 1.19 and round(stairs(3, 3) + 1 / 18, 2) == 1.22
    assert round(log(log(1e80)), 1) == 5.2
    print('ok')
