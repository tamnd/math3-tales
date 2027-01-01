"""The numbers of tale 12.1: places and arrows of four winds, and the ways of feathers."""
from fractions import Fraction
from math import cos, e, exp, hypot, isclose, log, pi, sin


def round_wind(x, y):
    return -y, x


def out_wind(x, y):
    return x, y


def low_wind(x, y):
    return x, -y


def steady_wind(x, y):
    return 1, 0.5


PILLOW = (2, 0)
LEDGER = [(1, 0), (2, 0), (2, 1), (0, 2), (-2, 0), (0, 0)]  # the places in the first table
MINUTES = [0, 1, 2, 3, 2 * pi]
LOW_START = (0.5, 2)
LOW_TIMES = [0, log(2), 2 * log(2)]


def round_feather(t, r=2):
    return r * cos(t), r * sin(t)


def low_feather(t):
    return LOW_START[0] * exp(t), LOW_START[1] * exp(-t)


def carried(wind, place, minutes, n=4000):
    """The way of a feather by small steps (fourth order), as a second calculation."""
    x, y = map(float, place)
    h = minutes / n
    for _ in range(n):
        a = wind(x, y)
        b = wind(x + h / 2 * a[0], y + h / 2 * a[1])
        c = wind(x + h / 2 * b[0], y + h / 2 * b[1])
        d = wind(x + h * c[0], y + h * c[1])
        x += h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
        y += h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
    return x, y


def near(p, q, eps=1e-6):
    return all(isclose(a, b, abs_tol=eps) for a, b in zip(p, q, strict=True))


if __name__ == '__main__':
    assert [round_wind(*p) for p in LEDGER] == [(0, 1), (0, 2), (-1, 2), (-2, 0), (0, -2), (0, 0)]
    assert len([(x, y) for x in range(-3, 4) for y in range(-3, 4)]) == 49
    # Oliver goes straight, the feather does not
    assert (PILLOW[0] + round_wind(*PILLOW)[0], PILLOW[1] + round_wind(*PILLOW)[1]) == (2, 2)
    table = [tuple(round(v, 2) for v in round_feather(t)) for t in MINUTES]
    assert table == [(2, 0), (1.08, 1.68), (-0.83, 1.82), (-1.98, 0.28), (2, 0)]
    arrows = [tuple(round(v, 2) for v in round_wind(*round_feather(t))) for t in MINUTES]
    assert arrows == [(0, 2), (-1.68, 1.08), (-1.82, -0.83), (-0.28, -1.98), (0, 2)]
    for t in MINUTES:
        assert near(round_feather(t), carried(round_wind, PILLOW, t) if t else PILLOW)
        x, y = round_feather(t)
        assert isclose(hypot(x, y), 2) and isclose(x * -y + y * x, 0)
    assert round(2 * pi, 2) == 6.28 and round(hypot(2 - table[1][0], 2 - table[1][1]), 2) == 0.97
    # straight out: each minute e times as far
    assert near(carried(out_wind, (2, 0), 1), (2 * e, 0))
    assert round(2 * exp(2 * pi)) == 1071  # hundreds of metres, about 107 km
    # the product stays
    low = [low_feather(t) for t in LOW_TIMES]
    assert all(near(a, b) for a, b in zip(low, [(0.5, 2), (1, 1), (2, 0.5)], strict=True))
    assert all(near(low_feather(t), carried(low_wind, LOW_START, t)) for t in LOW_TIMES[1:])
    assert [round(t, 2) for t in LOW_TIMES] == [0, 0.69, 1.39]
    # twice the wind: the same circle in half the time
    assert near(carried(lambda x, y: (-2 * y, 2 * x), PILLOW, pi), PILLOW)
    assert round(pi, 2) == 3.14
    # the gradients of two hills, by small exact steps
    h = Fraction(1, 1000)
    for f, wind in ((lambda x, y: (x * x + y * y) / 2, out_wind), (lambda x, y: (x * x - y * y) / 2, low_wind)):
        for x, y in ((Fraction(1), Fraction(2)), (Fraction(-3, 2), Fraction(1, 2))):
            assert ((f(x + h, y) - f(x - h, y)) / (2 * h), (f(x, y + h) - f(x, y - h)) / (2 * h)) == wind(x, y)
    print('ok')
