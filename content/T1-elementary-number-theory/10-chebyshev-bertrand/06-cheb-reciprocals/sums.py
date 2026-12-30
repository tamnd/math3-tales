"""The numbers of T1 10.6: the bowl with 1/p from each house, the bowl with 1/m from each stone, and the cupboard between them."""
from fractions import Fraction
from math import isqrt, log, prod

TOP = 5_200_000
_sieve = bytearray([1]) * (TOP + 1)
_sieve[0] = _sieve[1] = 0
for _d in range(2, isqrt(TOP) + 1):
    if _sieve[_d]:
        _sieve[_d * _d::_d] = bytes(len(range(_d * _d, TOP + 1, _d)))
SMALL = [p for p in range(1000) if _sieve[p]]


def bowl(marks):
    """The sum of 1/p at the given stones, and the houses at which it first exceeds 1, 2 and 3."""
    total, at, passed, k = 0., {}, [], 0
    marks = sorted(marks)
    i, p = 0, _sieve.find(1)
    while p != -1:
        while i < len(marks) and p > marks[i]:
            at[marks[i]] = total
            i += 1
        total, k = total + 1 / p, k + 1
        if total > len(passed) + 1:
            passed.append((p, k))
        p = _sieve.find(1, p + 1)
    return at, passed


def harmonic(x):
    return sum(1 / m for m in range(1, x + 1))


AT, PASSED = bowl([10 ** k for k in range(1, 7)] + [30])
MERTENS = .2614972

if __name__ == '__main__':
    assert Fraction(1, 2) + Fraction(1, 3) == Fraction(5, 6) and Fraction(5, 6) + Fraction(1, 5) == Fraction(31, 30)
    assert PASSED == [(5, 3), (277, 59), (5_195_977, 361_139)]
    # one step in a second to stone 2 * 10^18
    assert round(2e18 / 86400 / 365.25 / 1e9) == 63 and round(log(log(2e18)) + MERTENS, 2) == 4.0
    # halves, stones, squares
    assert sum(Fraction(1, 2 ** k) for k in range(1, 30)) == 1 - Fraction(1, 2 ** 29)
    for k in range(1, 12):
        block = sum(Fraction(1, m) for m in range(2 ** k + 1, 2 ** (k + 1) + 1))
        assert block >= Fraction(1, 2)
    assert all(harmonic(x) > log(x) and harmonic(x) >= log(x + 1) for x in range(1, 400))
    squares = sum(Fraction(1, m * m) for m in range(2, 300))
    assert squares < 1 and round(sum(1 / m ** 2 for m in range(2, 10 ** 6)), 3) == .645
    assert isqrt(10 ** 6) == 1000 and [sum(_sieve[:10 ** k + 1]) for k in (2, 4, 6)] == [25, 1229, 78_498]
    assert all(Fraction(1, m * (m - 1)) == Fraction(1, m - 1) - Fraction(1, m) > Fraction(1, m * m) for m in range(2, 200))
    # the cupboard
    product = prod(Fraction(p, p - 1) for p in (2, 3, 5, 7))
    assert product == Fraction(35, 8) and Fraction(2) * Fraction(3, 2) == 3 and 3 * Fraction(5, 4) == Fraction(15, 4)
    # its logarithm at stone 10 and the bowl there
    logs = sum(log(p / (p - 1)) for p in (2, 3, 5, 7))
    assert abs(logs - log(4.375)) < 1e-12 and round(logs, 3) == 1.476 and round(logs - AT[10], 1) == .3
    assert round(log(10), 3) == 2.303
    assert round(harmonic(10), 2) == 2.93 and round(log(10), 2) == 2.30 and harmonic(10) < product
    cells = [2 ** a * 3 ** b for a in range(12) for b in range(8)]
    assert len(set(cells)) == len(cells) and {m for m in range(1, 1000) if m // (m & -m) in (1, 3, 9, 27, 81, 243, 729)} <= set(cells)
    for x in range(2, 1000, 7):
        ps = [p for p in SMALL if p <= x]
        assert prod(p / (p - 1) for p in ps) >= harmonic(x) > log(x)
        assert sum(1 / p for p in ps) > log(log(x)) - 1
        assert sum(1 / (p * (p - 1)) for p in ps) < 1 and all(log(p / (p - 1)) < 1 / (p - 1) for p in ps)
    # the table
    want = {10: (1.176, .834, .342), 100: (1.803, 1.527, .276), 10 ** 6: (2.887, 2.626, .262)}
    for x, w in want.items():
        assert tuple(round(v, 3) for v in (AT[x], log(log(x)), AT[x] - log(log(x)))) == w, (x, AT[x])
    assert round(AT[10 ** 6] - log(log(10 ** 6)), 4) == .2615 and round(log(log(10 ** 100)), 2) == 5.44 and round(AT[30], 3) == 1.533
    assert round(10 ** 6 / 78_498) == 13
    assert 49.5 < log(10) ** -1 * 2.718281828459045 ** (5 - MERTENS) < 49.7 and 3.7 < log(49.62 * log(10)) - 1 < 3.8
    print('all numbers of the tale are right')
