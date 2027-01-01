"""The numbers of N2 5.3: a crate with two cranks, a cold evening, and a level path on the map of the hut."""
from fractions import Fraction as F


def crate(s, t):
    """The side of the square base and the height, in decimetres."""
    return s + t, s * t


def litres(s, t):
    x, y = crate(s, t)
    return x * x * y


def height(x, y):
    """Metres above the sea on the map of the hut, x and y in kilometres."""
    return 1200 + 100 * (3 * x - x ** 3 + 3 * y - y ** 3)


def slopes(x, y):
    return 300 * (1 - x * x), 300 * (1 - y * y)


S, T = 1, 2
X, Y = crate(S, T)
Z = litres(S, T)
ZX, ZY = 2 * X * Y, X * X
WAYS = {'s': (ZX * 1, ZY * T), 't': (ZX * 1, ZY * S)}
GROWTH = [(h, litres(S + h, T) - Z, 30 * h) for h in (F(1, 10), F(1, 100), F(1, 1000))]
MAST, CABIN = F('-0.05'), 2 * F('-0.3') + F('-0.05')
SPOT = (F(1, 2), 0)
EAST, NORTH = slopes(*SPOT)
LEVEL = -EAST / NORTH

if __name__ == '__main__':
    assert (X, Y, Z, ZX, ZY) == (3, 2, 18, 12, 9)
    assert WAYS == {'s': (12, 18), 't': (12, 9)} and sum(WAYS['s']) == 30 and sum(WAYS['t']) == 21
    # the second way: z = (s + t)^2 s t, and small steps to both sides
    h = F(1, 1000)
    assert abs((litres(1 + h, 2) - litres(1 - h, 2)) / (2 * h) - 30) < F(1, 1000)
    assert abs((litres(1, 2 + h) - litres(1, 2 - h)) / (2 * h) - 21) < F(1, 1000)
    assert 2 * 3 * 2 + 9 * 2 == 30
    assert [g[1] for g in GROWTH] == [F('3.142'), F('0.301402'), F('0.030014002')]
    assert [g[1] - g[2] for g in GROWTH] == [F('0.142'), F('0.001402'), F('0.000014002')]
    # the crate at s = 1.1: two walls and a lid, and the rest in the edges
    assert crate(F('1.1'), 2) == (F('3.1'), F('2.2'))
    wall, lid = 3 * 2 * F('0.1'), 9 * F('0.2')
    assert wall == F('0.6') and lid == F('1.8') and 2 * wall + lid == 3
    # the cold evening: w = 12 - 0.3 x - 0.05 t with x = 2 t
    def w(x, t):
        return 12 - F('0.3') * x - F('0.05') * t
    assert w(2 * 1, 1) - w(0, 0) == CABIN == F('-0.65') and w(0, 1) - w(0, 0) == MAST
    # the level path
    assert height(*SPOT) == F('1337.5') and (EAST, NORTH) == (225, 300) and LEVEL == F(-3, 4)
    assert EAST * 1 + NORTH * LEVEL == 0
    after = height(F('0.51'), F('-0.0075'))
    assert round(float(after), 3) == 1337.485 and height(F('0.51'), 0) == F('1339.7349')
    # a tenth of the walk makes a hundredth of the mistake, about 0.15 millimetres
    assert 1200 + 150 - F('12.5') == height(*SPOT)
    short = height(F('0.501'), F('-0.00075')) - height(*SPOT)
    assert round(float(short) * 1000, 2) == -.15 and round(float((after - height(*SPOT)) / short)) == 100
    # the line of 1200 metres is a straight line and an oval
    assert all(height(F(k, 4), -F(k, 4)) == 1200 for k in range(-8, 9))
    # the place where the path runs due north
    assert height(2, 1) == 1200 and slopes(2, 1) == (-900, 0) and 4 - 2 + 1 == 3
    # think about it
    assert 2 * 2 * 1 + 1 * 1 == 5 == 3 * 1 + 2 * 1 and F(-3 * 1, 3 * 4) == F(-1, 4) and 1 + 8 == 9
    print('ok')
