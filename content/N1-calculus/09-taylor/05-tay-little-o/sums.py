"""The numbers of tale 9.5: what is small beside h, and copies that need no derivative. The drawings import them."""
from fractions import Fraction as F
from math import exp, sqrt

PIECES = {'tenth': lambda h: h / 10, 'square': lambda h: h * h, 'hundred': lambda h: 100 * h * h}
STEPS = [F(1, 10), F(1, 100), F(1, 1000), F(1, 10**4), F(1, 10**5)]


def wall(name, h):
    """How long a piece is on the wall, in centimetres, if the drawing is enlarged until h is one metre."""
    return PIECES[name](F(h)) / F(h) * 100


def miss(m, h):
    """What the line 1 + m h leaves of the horn at the distance h."""
    return exp(h) - 1 - m * h


def times(p, q):
    """The product of two polynomials, lists of coefficients from the constant one on."""
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


ROOT = [F(1), F(1, 2), F(-1, 8)]
SLIDE = [F(1), F(1), F(1)]


def bell(x):
    return 1 / (1 + x * x)


def bell_copy(x):
    return 1 - x**2 + x**4


if __name__ == '__main__':
    assert [wall('tenth', h) for h in STEPS] == [10] * 5
    assert [wall('square', h) for h in STEPS[:3]] == [10, 1, F(1, 10)]
    assert [wall('hundred', h) for h in STEPS] == [1000, 100, 10, 1, F(1, 10)]
    # the bet: 100h^2 is at most q h for h up to q/100, and h^2 for h up to q
    for q in (F(1, 10), F(1, 100), F(1, 1000)):
        assert all(100 * h * h <= q * h for h in (q / 100, q / 200)) and 100 * (q / 99)**2 > q * q / 99
        assert q * q <= q * q and (2 * q)**2 > q * 2 * q
    # the horn with its ramp and with a wrong ramp, share of h
    assert [round(miss(1, h) / h, 4) for h in (.1, .01, .001)] == [.0517, .005, .0005]
    assert [round(miss(1.1, h) / h, 4) for h in (.1, .01, .001)] == [-.0483, -.095, -.0995]
    # the bell
    for i in range(-300, 301):
        x = i / 100
        assert abs(bell(x) - bell_copy(x) + x**6 / (1 + x * x)) < 1e-9
    assert bell_copy(.5) == .8125 and bell(.5) == .8 and round(bell(.1) - bell_copy(.1), 9) == -9.9e-7
    fourth = lambda x: 24 * (5 * x**4 - 10 * x**2 + 1) / (1 + x * x)**5
    h = 1e-2
    around = sum(c * bell(k * h) for k, c in zip((-2, -1, 0, 1, 2), (1, -4, 6, -4, 1), strict=True)) / h**4
    assert abs(around - fourth(0)) < .1 and fourth(0) == 24
    # the product
    whole = times(ROOT, SLIDE)
    assert whole == [1, F(3, 2), F(11, 8), F(3, 8), F(-1, 8)]
    g = lambda x: sqrt(1 + x) / (1 - x)
    assert abs((g(1e-3) - 1 - 1.5e-3) / 1e-6 - 11 / 8) < .01
    assert round(g(.1), 4) == 1.1653 and round(1 + .15 + .01375, 5) == 1.16375
    # the limit, and a calculator with ten places after the point
    x = 1e-5
    assert round(sqrt(1 + x), 10) == 1.000005 and round((sqrt(1.01) - 1 - .005) / 1e-4, 3) == -.124
    assert F(1, 8) * F(1, 10**10) == F(125, 10**13)
    # the questions
    assert times([1, 2, 1], SLIDE)[:3] == [1, 3, 4]
    print('ok')
