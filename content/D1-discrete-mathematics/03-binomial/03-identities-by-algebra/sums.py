"""The numbers of tale 3.3."""
from fractions import Fraction
from itertools import product
from math import comb

ROWERS = 'ABCD'
CREWS = [''.join(r for r, inside in zip(ROWERS, bits, strict=True) if inside) for bits in product((0, 1), repeat=4)]
PAIRS = [(c, c + 'D') for c in CREWS if 'D' not in c]
SEATS = [(k, comb(4, k), 2 ** k, comb(4, k) * 2 ** k) for k in range(5)]
HELM = [(k, comb(4, k), k * comb(4, k)) for k in range(5)]


def at(n, x):
    """The step n as one sum, with a number x in it."""
    return sum(comb(n, k) * x ** k for k in range(n + 1))


if __name__ == '__main__':
    assert len(CREWS) == 16 and len(PAIRS) == 8 and all((len(a) + len(b)) % 2 for a, b in PAIRS)
    assert sum(len(c) % 2 == 0 for c in CREWS) == 8
    assert at(4, 1) == 16 and at(4, -1) == 0 == 1 - 4 + 6 - 4 + 1 and at(0, -1) == 1
    assert [s[3] for s in SEATS] == [1, 8, 24, 32, 16] and at(4, 2) == 81 == 3 ** 4 == len(list(product('QLR', repeat=4)))
    assert at(4, 10) == 14641 == 11 ** 4 and at(5, 10) == 161051 == 11 ** 5
    assert 1 - 6 + 15 == 10 == comb(5, 2) and 1 - 4 + 6 == 3 == comb(3, 2)
    assert [h[2] for h in HELM] == [0, 4, 12, 12, 4] and sum(h[2] for h in HELM) == 32 == 4 * 8 == sum(map(len, CREWS))
    assert sum((k - 2) ** 2 * comb(4, k) for k in range(5)) == 16
    for n in range(1, 13):
        assert at(n, 1) == 2 ** n and at(n, -1) == 0 and at(n, 2) == 3 ** n
        assert sum(comb(n, k) for k in range(0, n + 1, 2)) == 2 ** (n - 1)
        assert sum(k * comb(n, k) for k in range(n + 1)) == n * 2 ** (n - 1)
        assert sum((k - Fraction(n, 2)) ** 2 * comb(n, k) for k in range(n + 1)) == Fraction(n, 4) * 2 ** n
        for m in range(n):
            assert sum((-1) ** k * comb(n, k) for k in range(m + 1)) == (-1) ** m * comb(n - 1, m)
    inside = sum(comb(100, k) for k in range(40, 61)) / 2 ** 100
    assert round(inside, 2) == 0.96
    assert sum(comb(6, k) * 4 ** k for k in range(7)) == 5 ** 6 == 15625
    print('ok', inside)
