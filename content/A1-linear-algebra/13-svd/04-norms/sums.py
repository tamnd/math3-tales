"""The numbers of A1 13.4: two machines with the same four numbers, three judges, and an error that grows."""
from math import cos, hypot, isclose, pi, sin, sqrt

FARMER = ((3, 0), (4, 0))
OTHER = ((0, 3), (4, 0))                # the same four numbers in other places
LUNCH = ((3, 0), (4, 5))
TURNED = ((5, 4), (0, 3))               # the lunch machine after a turn of 53.13 degrees to the right
STALL = (10, .1)
X, READ, GUESS = (1, 0), (10, .01), (1, .1)     # what goes in, what Oliver reads, what he says
RATIOS = ((1, 1), (4, 2), (10, 1), (10, .1), (10, .0001))


def go(m, p):
    return tuple(sum(a * x for a, x in zip(row, p, strict=True)) for row in m)


def values(m):
    (a, c), (b, d) = m
    p, q, r = a * a + b * b, a * c + b * d, c * c + d * d
    k = sqrt((p - r) ** 2 + 4 * q * q)
    return sqrt((p + r + k) / 2), sqrt(max(0.0, (p + r - k) / 2))


def frobenius(m):
    return sqrt(sum(v * v for row in m for v in row))


def judges(m):
    s = values(m)
    return s[0], frobenius(m), sum(s)


if __name__ == '__main__':
    assert sorted(sum(FARMER, ())) == sorted(sum(OTHER, ())) == [0, 0, 3, 4]
    assert values(FARMER) == (5, 0) and values(OTHER) == (4, 3)
    assert go(OTHER, (1, 0)) == (0, 4) and go(OTHER, (0, 1)) == (3, 0)
    assert judges(FARMER) == (5, 5, 5) and judges(OTHER) == (4, 5, 7)
    for m in (FARMER, OTHER, LUNCH, TURNED):
        s, f, n = judges(m)
        assert s <= f <= n + 1e-12 and isclose(f, hypot(*values(m)))
        # no arrow of length 1 is pulled more than the first judge says
        assert max(hypot(*go(m, (cos(k * pi / 180), sin(k * pi / 180)))) for k in range(360)) <= s + 1e-9
    # turning the paper
    c, d = .6, .8
    after = tuple((c * p + d * q, -d * p + c * q) for p, q in zip(*LUNCH, strict=True))
    assert [round(v, 9) for column in after for v in column] == [5, 0, 4, 3] and TURNED == ((5, 4), (0, 3))
    assert 9 + 16 + 25 == 25 + 16 + 9 == 50 and round(sqrt(50), 2) == 7.07 and round(values(LUNCH)[0], 2) == 6.71
    assert sum(sum(LUNCH, ())) == sum(sum(TURNED, ())) == 12        # an accident: the plain sum is no test here
    # the stall
    assert go(((10, 0), (0, .1)), X) == (10, 0)
    assert all(isclose(READ[i] / STALL[i], GUESS[i]) for i in (0, 1))
    assert isclose((READ[1] / 10) * 100, GUESS[1] / 1) and isclose(READ[1] / 10, .001)
    assert [round(a / b) for a, b in RATIOS] == [1, 2, 10, 100, 100000]
    assert [round(.001 * a / b, 6) for a, b in RATIOS] == [.001, .002, .01, .1, 100]
    assert (4 + 3) ** 2 == 25 + 2 * 4 * 3 == 49 and isclose(.1 / 10, 1 / 100)
    assert isclose(.004 / 4, .001) and isclose(.004 / 2, .002)
    # the kind case: the arrow (0, 1), and the slip along the strong arm
    assert isclose(.0001 / .1, .001) and isclose(.0001 / 10, .00001)
    assert isclose(values(LUNCH)[0] / values(LUNCH)[1], 3) and round(4 / 3, 2) == 1.33
    # determinants warn of nothing
    assert isclose(10 * .1, 1) and isclose(.1 * .1, .01) and isclose(.1 ** 100, 1e-100)
    assert str(f'{1e-100:.100f}').count('0') == 100 and f'{1e-100:.100f}'.endswith('1')     # one 0 before the point and 99 after it
    # think about it
    assert (6, hypot(6, 2, 3), 11) == (6, 7, 11) and 6 / 2 == 3
    assert isclose(.002 * 50, .1)
