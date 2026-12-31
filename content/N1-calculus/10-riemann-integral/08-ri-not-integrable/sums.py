"""The numbers of tale 10.8: blades of grass at each fraction of a metre, the shorter blades, and the ribbons that are halved."""
from fractions import Fraction as F
from math import gcd, sqrt


def fractions(q):
    """All fractions from 0 to 1 with a bottom of at most q."""
    return sorted({F(p, n) for n in range(1, q + 1) for p in range(n + 1)})


def listed(count):
    """The first blades in the order of the list: 0, 1, 1/2, 1/3, 2/3, 1/4, ..."""
    out, n = [F(0), F(1)], 2
    while len(out) < count:
        out += [F(p, n) for p in range(1, n) if gcd(p, n) == 1]
        n += 1
    return out[:count]


LONG, WIDTH = fractions(9), F(3, 1000)

if __name__ == '__main__':
    assert listed(8) == [0, 1, F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(1, 5)]
    assert len(set(listed(500))) == 500
    # Alice sits on the posts, Oliver a diagonal further on, and he stays in the same strip
    for n in (10, 100, 1000):
        assert 0 < sqrt(2) / (10 * n) < 1 / n and sum(F(1, n) for _ in range(n)) == 1
    assert round(sqrt(2), 3) == 1.414
    # the price of one square metre: 3 crowns for 100, a crown has 100 pennies
    assert F(3, 100) * 100 == 3
    # one blade after the other: the days, and five strips of a millimetre
    assert sum(F(1, 2 ** k) for k in range(40)) < 2 and 2 - sum(F(1, 2 ** k) for k in range(40)) == F(1, 2 ** 39)
    assert 5 * F(1, 1000) == F(5, 1000)
    # the shorter blades: 29 are longer than ten centimetres, each in a strip of three millimetres
    assert len(LONG) == 29 and all(F(1, x.denominator) > F(1, 10) for x in LONG)
    assert min(b - a for a, b in zip(LONG, LONG[1:], strict=False)) == F(1, 72) > WIDTH
    assert 29 * WIDTH == F('0.087') and F('0.087') + F('0.1') == F('0.187') < F('0.2')
    # the ribbons: 5 cm, then half of it, and so on. What is missing from ten is always the last ribbon
    for k in range(1, 40):
        assert 10 - sum(F(5, 2 ** i) for i in range(k)) == F(5, 2 ** (k - 1))
    # the narrow strip of the example: a blade at 0.714, and the diagonal of a tile of a tenth of a millimetre further on
    assert .7135 < .714 < .714 + sqrt(2) / 10000 < .716 and round(sqrt(2) / 10000, 5) == .00014
    # the questions
    assert sum(F(k, 10) * F(1, 10) for k in range(1, 11)) == F('0.55')
    assert all(sum(F(k, n) * F(1, n) for k in range(1, n + 1)) == F(n + 1, 2 * n) > F(1, 2) for n in range(1, 60))
    assert F(52) + 19 * 2 == 90 and F(1, 20) < F(51, 1000)
    print('10.8: all sums right')
