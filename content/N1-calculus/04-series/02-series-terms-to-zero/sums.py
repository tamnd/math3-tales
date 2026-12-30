"""The numbers of N1 4.2: the flat stones, the bundles, the blocks and the sticker album."""
from fractions import Fraction as F
from math import fsum, log

LENGTH = 2          # metres, one stone
THICK = 0.05        # metres


def harmonic(n):
    """The overhang of n stones in metres, exact."""
    return sum((F(1, k) for k in range(1, n + 1)), F(0))


def reach(n):
    return fsum(1 / k for k in range(1, n + 1))


def first(metres):
    """The first pile that hangs out farther than the given metres."""
    total, n = 0.0, 0
    while total <= metres:
        n += 1
        total += 1 / n
    return n


def bundle(k):
    """The terms after 1/2**(k-1) up to 1/2**k."""
    return [F(1, j) for j in range(2 ** (k - 1) + 1, 2 ** k + 1)]


def block(n):
    return harmonic(2 * n) - harmonic(n)


BETS = [1, 2, 3, 4, 5]
PILES = [first(m) for m in (2, 3, 4, 5)]
ALBUM = 50

if __name__ == '__main__':
    assert [str(harmonic(n)) for n in (1, 2, 3, 4)] == ['1', '3/2', '11/6', '25/12']
    assert PILES == [4, 11, 31, 83]
    assert [f'{reach(n):.3f}' for n in (3, 4, 11, 31, 83)] == ['1.833', '2.083', '3.020', '4.027', '5.002']
    assert reach(10) < 3 and reach(30) < 4 and reach(82) < 5
    assert first(6) == 227 and first(10) == 12367 and abs(12367 * THICK - 618.35) < 1e-9
    # balance: n - 1 stones with the centre at 0 and one stone with the centre 1 metre back
    for n in range(1, 200):
        assert (F(n - 1) * 0 + 1) / n == F(1, n)
    for k in range(1, 9):
        b = bundle(k)
        assert len(b) == 2 ** (k - 1) and sum(b) >= F(1, 2) and min(b) == F(1, 2 ** k)
        assert harmonic(2 ** k) >= 1 + F(k, 2)
        assert harmonic(2 ** k - 1) <= k
    assert [f'{float(sum(bundle(k))):.3f}' for k in (1, 2, 3, 4, 5)] == ['0.500', '0.583', '0.635', '0.663', '0.678']
    assert 1 + F(18, 2) == 10 and 2 ** 18 == 262144
    assert len(str(2 ** 100)) == 31
    # walks 1/2, 1/4, ... with any signs: a block after the n-th is shorter than 1/2**n
    assert all(sum(F(1, 2 ** k) for k in range(n + 1, m)) < F(1, 2 ** n) for n in range(12) for m in range(n + 2, 30))
    assert F(1, 2 ** 7) < F(1, 100) <= F(1, 2 ** 6) and F(1, 2 ** 10) < F(1, 1000) <= F(1, 2 ** 9)
    assert all(len(bundle(k)) == 1 + sum(len(bundle(j)) for j in range(1, k)) for k in range(1, 9))
    assert 2 ** 100 * THICK / 9.46e15 > 6e12          # light years; what we can see is about 9.3e10 across
    for n in range(1, 60):
        assert block(n) >= F(1, 2)
    assert [f'{float(block(n)):.3f}' for n in (1, 4, 8, 16)] == ['0.500', '0.635', '0.663', '0.678']
    assert all(log(n + 1) <= reach(n) <= 1 + log(n) for n in range(1, 500))
    assert round(ALBUM * reach(ALBUM)) == 225
    assert F(1000, 1001) > F(99, 100)
    # question 1: only even stones; question 3: tenths and hundredths of the harmonic steps
    assert abs(reach(1000) / 2 - 3.7427) < 1e-4
    assert first(4) == 31 and harmonic(31) / 2 > 2 and harmonic(30) / 2 < 2
    print('ok')
