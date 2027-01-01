"""The numbers of N2 5.5: the model of a pass with three valleys, five other mountains, and a dairy."""
from fractions import Fraction as F
from math import cos, hypot, isclose, pi, sin


def model(x, y):
    """The height of the model. One unit of the place is 10 cm, the height is in cm."""
    return x ** 3 - 3 * x * y * y


def arrow(x, y):
    """The two slopes of the model at a place."""
    return 3 * x * x - 3 * y * y, -6 * x * y


def euler(x, y):
    a, b = arrow(x, y)
    return x * a + y * b


SPOT = (2, 1)
FAR = (4, 2)
TIMES = [F(1, 2), 1, 2, 3]
RAY = [(t, (2 * t, t), model(2 * t, t)) for t in TIMES]
NEAR = model(F('2.02'), F('1.01'))
HELPERS, GOATS = 8, 27
CHEESES = round((HELPERS ** 2 * GOATS) ** (1 / 3))
PER_HELPER, PER_GOAT = F(2, 3) * F(CHEESES, HELPERS), F(1, 3) * F(CHEESES, GOATS)

if __name__ == '__main__':
    assert [r[2] for r in RAY] == [F(1, 4), 2, 16, 54]
    assert all(model(t * x, t * y) == t ** 3 * model(x, y) for t in TIMES for x in range(-3, 4) for y in range(-3, 4))
    # the two boards: the highest place of a round board with radius r is r^3
    for r, top in ((3, 27), (6, 216)):
        assert isclose(max(model(r * cos(pi * k / 180), r * sin(pi * k / 180)) for k in range(360)), top)
    for k in (1, 2):        # the other two ridges
        assert isclose(model(6 * cos(2 * pi * k / 3), 6 * sin(2 * pi * k / 3)), 216)
    assert model(3, 0) == 27 and model(6, 0) == 216 and (2 * 3 * 10, 2 * 6 * 10) == (60, 120)
    assert hypot(2, 1) < 3 and hypot(4, 2) < 6
    # one per cent farther
    assert NEAR == F('2.060602') and round(float(NEAR / 2 - 1) * 100, 2) == 3.03
    assert arrow(*SPOT) == (9, -12) and 9 * F('0.02') - 12 * F('0.01') == F('0.06') and euler(*SPOT) == 18 - 12 == 6 == 3 * model(*SPOT)
    h = F(1, 10 ** 6)
    assert abs((model(2 + h, 1) - model(2 - h, 1)) / (2 * h) - 9) < h and abs((model(2, 1 + h) - model(2, 1 - h)) / (2 * h) + 12) < h
    assert arrow(1, 2) == (-9, -12) and euler(1, 2) == -33 and model(1, 2) == -11
    assert all(euler(x, y) == 3 * model(x, y) for x in range(-5, 6) for y in range(-5, 6))
    # the doubled place
    assert model(*FAR) == 16 and arrow(*FAR) == (36, -48) and euler(*FAR) == 144 - 96 == 48 == 3 * 16
    # the other mountains at (3, 4) and (6, 8)
    assert (hypot(3, 4), hypot(6, 8)) == (5, 10) and (3 * 4, 6 * 8) == (12, 48) and F(3, 4) == F(6, 8)
    assert (9 + 4, 36 + 8) == (13, 44) and (1 + 0, 4 + 0) == (1, 4) and (0 + 1, 0 + 2) == (1, 2)
    assert 3 * F(1, 4) + 4 * F(-3, 16) == 0
    # the dairy
    assert isclose(8 ** (2 / 3) * 27 ** (1 / 3), 12) and CHEESES == 12
    assert (PER_HELPER, PER_GOAT) == (1, F(4, 27)) and HELPERS * PER_HELPER == 8 and GOATS * PER_GOAT == 4
    assert isclose(16 ** (2 / 3) * 54 ** (1 / 3), 24) and round(9 ** (2 / 3) * 3 - 12, 2) == .98
    assert round(4 * 28 ** (1 / 3) - 12, 3) == .146 and round(4 / 27, 3) == .148
    # think about it
    assert 6 * 1 + 2 * 4 == 14 == 2 * (3 * 1 * 1 + 1 * 4) and 3 * F(1, 9) - 1 * F(3, 9) == 0
    assert euler(1, 0) == 3 and (5 * 2 + 4 * 3) / 2 == 11
    print('ok')
