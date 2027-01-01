"""The numbers of A2 6.6: a plate with 0 or 0.0001 at the bottom left, longer stairs with a small return, and the two drawers."""
import sys
from fractions import Fraction as F
from math import cos, isclose, log10, pi, sin
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from stairs import at, block, columns, less, mul, power, rank, ranks

GRAIN = F(1, 10 ** 4)
MOVED = {2: -8, 4: -4, 8: -2, 16: -1}          # steps of the stair: the power of ten by which its number moves, for the grain 10^-16


def back(n, e, number=0):
    """A stair of n steps with e at the bottom left: what falls from step 1 comes back to step n, times e."""
    a = [list(row) for row in block(n, number)]
    a[n - 1][0] += e
    return tuple(map(tuple, a))


def circle(n, radius):
    """The n complex numbers whose n-th power is radius ** n."""
    return [(radius * cos(2 * pi * k / n), radius * sin(2 * pi * k / n)) for k in range(n)]


if __name__ == '__main__':
    first, second = back(2, 0, 1), back(2, GRAIN, 1)
    assert first == ((1, 1), (0, 1)) and second == ((1, 1), (F(1, 10000), 1))
    # two different numbers, each with its arrow
    for s in (F(1, 100), -F(1, 100)):
        assert at(second, (1, s)) == (1 + s, (1 + s) * s) and (1 + s - 1) ** 2 == GRAIN
    assert at(second, (1, F(1, 100))) == (F('1.01'), F('0.0101')) and at(second, (1, -F(1, 100))) == (F('0.99'), F('-0.0099'))
    s = columns((1, F(1, 100)), (1, -F(1, 100)))
    assert mul(second, s) == mul(s, ((F('1.01'), 0), (0, F('0.99')))) and rank(s) == 2
    assert ranks(less(first, 1), 2) == [2, 1, 0] and ranks(less(second, 1), 2) == [2, 2, 2] and ranks(less(second, F('1.01')), 2) == [2, 1, 1]
    # once round: n beats multiply everything by the grain
    for n in (2, 3, 4, 8, 16):
        e = F(1, 10 ** 16)
        m = power(back(n, e), n)
        assert m == tuple(tuple(e if i == j else 0 for j in range(n)) for i in range(n))
    for n, p in MOVED.items():
        assert n * p == -16
        s = F(1, 10 ** -p)
        v = tuple(s ** j for j in range(n))
        assert at(back(n, F(1, 10 ** 16)), v) == tuple(s * c for c in v) and isclose(-16 / n, log10(s))
    for s in (1, 1j, -1, -1j):                               # four steps, grain 10^-4: 0.1 times 1, i, -1, -i, in whole tenths
        assert s ** 4 == 1
    assert F(1, 10) ** 8 == F(1, 10 ** 8) and len({(round(x, 9), round(y, 9)) for x, y in circle(8, .1)}) == 8
    # a minus sign: the recipe (t - 1)^2 + 0.0001 has no real root
    assert all((t - 1) ** 2 + GRAIN > 0 for t in (F(k, 1000) for k in range(3000)))
    # a small number above the diagonal is still a whole stair
    flat = ((1, GRAIN), (0, 1))
    u = ((GRAIN, 0), (0, 1))
    assert mul(flat, u) == mul(u, first) and ranks(less(flat, 1), 2) == [2, 1, 0]
    # a long stair: 52 steps and a grain of 2^-52 give 0.5 and -0.5; the mean of 1.01 and 0.99 is 1
    for s in (F(1, 2), -F(1, 2)):
        v = tuple(s ** j for j in range(52))
        assert at(back(52, F(1, 2 ** 52)), v) == tuple(s * c for c in v)
    assert F(1, 2 ** 52) < F(1, 10 ** 15) and (F('1.01') + F('0.99')) / 2 == 1
    # more digits
    for d in (4, 8, 16):
        s = F(1, 10 ** (d // 2))
        assert s * s == F(1, 10 ** d) and ranks(back(2, F(1, 10 ** d)), 2) == [2, 2, 2]
    # singular values of the stair part: the squares are the eigenvalues of N^T N
    a = back(2, GRAIN)
    assert mul(tuple(zip(*a, strict=True)), a) == ((GRAIN ** 2, 0), (0, 1))
    # the questions
    for s in (F(1, 50), -F(1, 50)):
        assert at(back(2, F(4, 10 ** 4), 1), (1, s)) == (1 + s, (1 + s) * s)
    assert F(1, 10) ** 3 == F(1, 1000) and at(back(3, F(1, 1000)), (1, F(1, 10), F(1, 100))) == (F(1, 10), F(1, 100), F(1, 1000))
    assert F('0.9998') ** 2 == F('0.99960004') and 4 * F('5.0001') * GRAIN == F('0.00200004') and F('0.9996') - F('0.0021') > 0
    print('ok')
