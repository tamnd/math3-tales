"""The numbers of the tale "Flat at the Top". The program stops at the first false claim."""
from fractions import Fraction as F


def volume(x):
    """The box from a sheet of 12 by 12 centimetres with squares of the side x cut out."""
    return x * (12 - 2 * x) ** 2


def volume_slope(x):
    return 12 * (x - 2) * (x - 6)


def path(x):
    """The garden path: metres above the river, x in tens of metres."""
    return x ** 3 - F(9, 2) * x ** 2 + 6 * x if not isinstance(x, float) else x ** 3 - 4.5 * x ** 2 + 6 * x


def path_slope(x):
    return 3 * (x - 1) * (x - 2)


def coal(v):
    """Kilograms of coal for one kilometre at v kilometres an hour, if an hour costs 100 + v^2."""
    return (100 + v * v) / v


BOXES = [volume(x) for x in range(7)]

if __name__ == '__main__':
    assert BOXES == [0, 100, 128, 108, 64, 20, 0]
    assert 12 - 2 * 4 == 4 and volume(4) == 4 ** 3 == volume(2) / 2       # the cube holds half
    grid = [F(k, 1000) for k in range(6001)]
    assert max(grid, key=volume) == 2 and all(volume(x) < 128 for x in grid if x != 2)
    assert all(128 - volume(x) == 4 * (x - 2) ** 2 * (8 - x) for x in grid)                 # an exact reason
    for x in grid:
        assert volume(x) == 4 * x ** 3 - 48 * x ** 2 + 144 * x
        assert volume_slope(x) == 12 * x ** 2 - 96 * x + 144
    h = F(1, 10 ** 6)
    for x in (F(1), F(2), F(3), F(5)):
        assert abs((volume(x + h) - volume(x)) / h - volume_slope(x)) < F(1, 1000)
    assert volume_slope(1) == 60 and volume_slope(3) == -36 and volume_slope(2) == volume_slope(6) == 0
    # one more bend, on both sides of 2
    steps = {F(1): -20, F(1, 10): F(-236, 100), F(1, 100): F(-2396, 10000), F(-1): 28, F(-1, 10): F(244, 100), F(-1, 100): F(2404, 10000)}
    for d, slope in steps.items():
        assert (volume(2 + d) - 128) / d == slope, (d, (volume(2 + d) - 128) / d)
    assert volume(F(21, 10)) == F(127764, 1000) and volume(F(19, 10)) == F(127756, 1000)
    # the path in the garden
    assert [path(F(x)) for x in range(4)] == [0, F(5, 2), 2, F(9, 2)]
    way = [F(k, 1000) for k in range(3001)]
    assert all(path(x) <= F(5, 2) for x in way if abs(x - 1) < 1) and all(path(x) >= 2 for x in way if abs(x - 2) < 1)
    assert max(way, key=path) == 3 and min(way, key=path) == 0 and path_slope(3) == 6
    for x in way:
        assert path_slope(x) == 3 * x ** 2 - 9 * x + 6
    assert path(F(5, 2)) == F(5, 2)                                                            # past 2.5 it is higher than the bump
    # the steamer
    assert [coal(F(v)) for v in ('5', '8', '10', '12.5', '20')] == [25, F(41, 2), 20, F(41, 2), 25]
    assert all(coal(F(v, 100)) > 20 for v in range(500, 2001) if v != 1000)
    # the questions
    assert all((F(k, 100)) * (40 - 2 * F(k, 100)) <= 200 for k in range(2001)) and 10 * (40 - 20) == 200
    three = [F(k, 100) for k in range(201)]
    assert max(three, key=lambda x: x ** 3 - 3 * x) == 2 and min(three, key=lambda x: x ** 3 - 3 * x) == 1
    print('ok')
