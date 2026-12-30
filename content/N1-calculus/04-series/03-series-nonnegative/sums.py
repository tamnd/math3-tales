"""The numbers of N1 4.3: the bill of the slabs, the bill of the neighbour, and the bundles for each power."""
from fractions import Fraction as F
from math import fsum, pi


def slab(n):
    return F(1, n * n)


def neighbour(n):
    return F(1) if n == 1 else F(1, (n - 1) * n)


def total(item, n):
    return sum((item(k) for k in range(1, n + 1)), F(0))


def odd_bill(n):
    return F(2 * n + 1, n ** 3 + n)


def ratio(n):
    return odd_bill(n) / slab(n)


SLABS = [float(total(slab, n)) for n in range(1, 21)]
RATIOS = [float(ratio(n)) for n in range(1, 21)]
CEILING = 2

if __name__ == '__main__':
    assert [str(slab(n)) for n in (1, 2, 3, 4)] == ['1', '1/4', '1/9', '1/16']
    assert [str(neighbour(n)) for n in (1, 2, 3, 4)] == ['1', '1/2', '1/6', '1/12']
    assert [f'{float(total(slab, n)):.3f}' for n in (1, 2, 3, 4, 10, 100)] == ['1.000', '1.250', '1.361', '1.424', '1.550', '1.635']
    assert f'{fsum(1 / k ** 2 for k in range(1, 1001)):.3f}' == '1.644'
    assert [f'{float(total(neighbour, n)):.3f}' for n in (1, 2, 3, 4, 10, 100)] == ['1.000', '1.500', '1.667', '1.750', '1.900', '1.990']
    for n in range(1, 60):
        assert slab(n) <= neighbour(n) and total(neighbour, n) == 2 - F(1, n) and total(slab, n) < 2
    assert abs(pi ** 2 / 6 - 1.6449) < 1e-4 and abs(2 - pi ** 2 / 6 - 0.355) < 1e-3
    # columns of slabs in a room 2 long and 1 wide
    for k in range(0, 9):
        sides = [F(1, j) for j in range(2 ** k, 2 ** (k + 1))]
        assert sum(sides) <= 1 and max(sides) == F(1, 2 ** k) and sum(s * s for s in sides) <= F(1, 2 ** k)
    # powers: the bundle factor
    assert [f'{2 ** (1 - p):.3f}' for p in (0.5, 1, 1.1, 2, 3)] == ['1.414', '1.000', '0.933', '0.500', '0.250']
    assert [sum(F(1, n ** 3) for n in r) <= b for r, b in ((range(4, 8), F(4, 64)), (range(8, 16), F(8, 512)))] == [True, True]
    assert 1 / (1 - F(1, 4)) == F(4, 3) and abs(1024 ** 1.1 - 2048) < 1e-9 and 2 ** 10 == 1024
    assert 14.9 < 1 / (1 - 2 ** (1 - 1.1)) < 15
    for p in (1.1, 1.5, 2, 3):
        for k in range(0, 10):
            assert fsum(j ** -p for j in range(2 ** k, 2 ** (k + 1))) <= (2 ** (1 - p)) ** k + 1e-12
    assert [str(odd_bill(n)) for n in (1, 2, 3)] == ['3/2', '1/2', '7/30']
    assert [f'{float(ratio(n)):.3f}' for n in (1, 2, 3, 10, 100)] == ['1.500', '2.000', '2.100', '2.079', '2.010']
    assert all(slab(n) < ratio(n) * slab(n) < 3 * slab(n) for n in range(1, 400))
    assert total(lambda k: F(9, 10 ** k), 6) == 1 - F(1, 10 ** 6)
    # answers: 1/(n*n+5) below 1/n^2; 1/sqrt(n) above 1/n; without the third line
    assert all(F(1, n * n + 5) < slab(n) for n in range(1, 50))
    # history: the harmonic items without a digit 9, in bundles of one, two, three and four digits
    for d in range(1, 5):
        free = [j for j in range(10 ** (d - 1), 10 ** d) if '9' not in str(j)]
        assert len(free) == 8 * 9 ** (d - 1) and sum(1 / j for j in free) <= 8 * 0.9 ** (d - 1)
    assert F(8) / (1 - F(9, 10)) == 80
    print('ok')
