"""Every number of N1 6.3 that a reader can check: three ridges without a highest point, one with two, and a fence."""
from fractions import Fraction as F

EDGE, TOP = 100, 1250                                                            # the first ridge: 100 m long, the last point is missing
FLAGS = [F(1), F(1, 10), F(1, 100), F(1, 1000)]                                  # metres from the edge at two, three, four and five o'clock
PEBBLES = [F(95, 100), F(3999, 1000), F(97, 100), F(39995, 10000), F(98, 100), F(39997, 10000)]


def ridge(x):
    """The height at x metres from the hut, for x below 100."""
    return 1200 + F(x) / 2


def sunk(x):
    """The second ridge, with its peak at 50 metres. The stone at the peak has sunk by 10 metres."""
    return 1240 if x == 50 else 1250 - abs(F(x) - 50) / 2


def wall(x):
    """The wall on the napkin: the height in metres at x kilometres from its end."""
    return 100 / x


def crest(x):
    """The fourth ridge: the height in metres at x kilometres."""
    u = x - 2
    return 1200 + 50 * (u**3 - 3 * u)


def area(x):
    return x * (20 - x)


if __name__ == '__main__':
    assert ridge(0) == 1200 and [ridge(EDGE - d) for d in FLAGS] == [F('1249.5'), F('1249.95'), F('1249.995'), F('1249.9995')]
    assert all(ridge(EDGE - d / 2) > ridge(EDGE - d) for d in FLAGS) and ridge(100) == TOP
    assert sunk(50) == 1240 and all(sunk(50 + F(1, k)) < sunk(50 + F(1, 2 * k)) < 1250 for k in range(1, 500))
    assert (wall(1), wall(F(1, 10)), wall(F(1, 1000)), wall(F(1, 100000))) == (100, 1000, 100_000, 10_000_000)
    assert wall(F(1, 4_000_000)) == 400_000_000                                  # a quarter of a millimetre from the end: 400,000 km, about as far as the Moon
    # the fourth ridge
    assert [crest(x) for x in (0, 1, 2, 3, 4)] == [1100, 1300, 1200, 1100, 1300]
    grid = [F(k, 500) for k in range(2001)]
    assert all(1300 - crest(x) == 50 * (4 - x) * (x - 1)**2 and crest(x) - 1100 == 50 * x * (x - 3)**2 for x in grid)
    assert [x for x in grid if crest(x) == 1300] == [1, 4] and [x for x in grid if crest(x) == 1100] == [0, 3] and all(1100 <= crest(x) <= 1300 for x in grid)
    short = [1300 - crest(x) for x in PEBBLES]
    assert all(0 < d < F(1, n) for n, d in enumerate(short, 1))
    print([round(float(d), 2) for d in short], [round(float(crest(x)), 2) for x in PEBBLES])
    assert [round(float(d), 2) for d in short] == [.38, .45, .14, .22, .06, .13]
    assert [round(float(crest(x)), 2) for x in PEBBLES] == [1299.62, 1299.55, 1299.86, 1299.78, 1299.94, 1299.87]
    # the fence
    assert all(area(F(k, 10)) == 100 - (F(k, 10) - 10)**2 <= 100 for k in range(201)) and area(10) == 100 and area(0) == area(20) == 0
    # the questions
    assert all((x - 2)**2 >= 0 for x in range(5)) and F(1, 1 + 100**2) > 0
