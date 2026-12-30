"""Each number of T1 8.2: the product of two pairs, the repairs for 83 and 61, and the correct digits of the root of 2."""
from math import isqrt

STEP = (3, 2)


def miss(d, p):
    return p[0] ** 2 - d * p[1] ** 2


def wed(d, p, q):
    """The pair of the product (x + y root d)(u + v root d)."""
    (x, y), (u, v) = p, q
    return x * u + d * y * v, x * v + y * u


def chain(n):
    out = [(1, 0)]
    for _ in range(n):
        out.append(wed(2, out[-1], STEP))
    return out


CHAIN = chain(4)
SQUARED = [(3, 2), (17, 12), (577, 408), (665857, 470832)]
ROOT = str(isqrt(2 * 10 ** 60))
ROOT = ROOT[0] + '.' + ROOT[1:]


def decimal(x, y, digits):
    """x/y with the digits cut off, not rounded."""
    s = str(x * 10 ** digits // y)
    return s[0] + '.' + s[1:]


def common(a, b):
    """How many digits of two decimals are the same from the start."""
    n = 0
    while a[n] == b[n]:
        n += 1
    return len(a[:n].replace('.', ''))


DIGITS = [common(decimal(x, y, 40), ROOT) for x, y in SQUARED]

if __name__ == '__main__':
    assert miss(2, (20, 14)) == 8 and miss(2, (51, 24)) == 1449 and miss(2, (6, 4)) == 4
    assert wed(2, (3, 2), (3, 2)) == (17, 12) and wed(2, (3, 2), (17, 12)) == (99, 70) and miss(2, (99, 70)) == 1
    assert (9 + 8, 6 + 6) == (17, 12) and 99 ** 2 == 9801 and 2 * 70 ** 2 == 9800
    assert CHAIN == [(1, 0), (3, 2), (17, 12), (99, 70), (577, 408)] and all(miss(2, p) == 1 for p in CHAIN)
    assert wed(2, (17, 12), (3, -2)) == (3, 2) and wed(2, (3, 2), (3, -2)) == (1, 0) and wed(2, (1, 0), (3, -2)) == (3, -2)
    # the misses multiply, for each d and each two pairs that we try; the reason is in the text
    for d in (2, 3, 61, 83):
        for p in ((3, 2), (9, 1), (7, 5), (8, 1)):
            for q in ((1, 1), (17, 12), (2, 9)):
                assert miss(d, wed(d, p, q)) == miss(d, p) * miss(d, q)
    # repairs
    assert miss(2, (1, 1)) == -1 and wed(2, (1, 1), (1, 1)) == (3, 2) and miss(2, (7, 5)) == -1 and wed(2, (7, 5), (7, 5)) == (99, 70)
    assert miss(83, (9, 1)) == -2 and wed(83, (9, 1), (9, 1)) == (164, 18) and miss(83, (164, 18)) == 4 and miss(83, (82, 9)) == 1
    assert 82 ** 2 == 6724 and 83 * 81 == 6723
    assert miss(61, (8, 1)) == 3 and wed(61, (8, 1), (8, 1)) == (125, 16) and miss(61, (125, 16)) == 9 and 125 % 3 and 16 % 3
    assert miss(6, (3, 1)) == 3 and wed(6, (3, 1), (3, 1)) == (15, 6) and miss(6, (15, 6)) == 9 and miss(6, (5, 2)) == 1
    # the error of 17/12 is about 1/407, and the error of its child is less than 1/408^2
    assert round(8 ** .5 * 144) == 407 and 2 * 17 * 12 == 408 and 577 / 408 - 2 ** .5 < 1 / 408 ** 2
    # each squaring is the mean of r and 2/r, and gives about twice the digits
    for a, b in zip(SQUARED[:-1], SQUARED[1:], strict=True):
        assert wed(2, a, a) == b and b[0] * 2 * a[0] * a[1] == b[1] * (a[0] ** 2 + 2 * a[1] ** 2)
    assert ROOT.startswith('1.41421356237309504') and DIGITS == [1, 3, 6, 12]
    assert [decimal(x, y, n) for (x, y), n in zip(SQUARED, (1, 6, 9, 15), strict=True)] == ['1.5', '1.416666', '1.414215686', '1.414213562374689']
    # the rope rule: 1 + 1/3 + 1/(3*4) - 1/(3*4*34)
    assert 408 + 136 + 34 - 1 == 577 and 3 * 4 * 34 == 408
    # question 3 of the tale: 1 and -1 give -1
    assert miss(2, wed(2, (3, 2), (1, 1))) == -1 and wed(2, (3, 2), (1, 1)) == (7, 5)
    print('ok')
