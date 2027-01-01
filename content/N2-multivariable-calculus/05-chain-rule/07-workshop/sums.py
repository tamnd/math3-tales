"""The numbers of the workshop of N2 Chapter 5: the two handles, the sugar cubes, the plate and the puzzles."""
from fractions import Fraction as F
from math import cos, hypot, isclose, pi


def machine(x, y):
    """The two dials for the handles at x and y."""
    u, v = x + y * y, x * y
    return u * v, u + v


def slopes(x, y):
    """The slopes of the first dial."""
    return 2 * x * y + y ** 3, x * x + 3 * x * y * y


def keep(x, want=10):
    """The place of the second handle at which the first dial shows the number that we want."""
    a, b = 0.0, 10.0
    for _ in range(80):
        m = (a + b) / 2
        a, b = (a, m) if machine(x, m)[0] > want else (m, b)
    return a


TRIES = [F('1.54'), F('1.6'), F('1.62'), F('1.7')]
SEEN = [round(float(machine(F('1.5'), y)[0]), 2) for y in TRIES]
CUBES = [n ** 3 for n in range(1, 6)]
LAYERS = [b - a for a, b in zip(CUBES, CUBES[1:], strict=False)]
PARTS = [(b * b - a * a) // 4 for a, b in ((0, 2), (2, 4), (4, 6), (6, 8))]

if __name__ == '__main__':
    assert machine(1, 2) == (10, 7) and slopes(1, 2) == (12, 13)
    assert round(12 / 13 * .5, 2) == .46 and round(2 - 12 / 13 * .5, 2) == 1.54
    assert SEEN == [8.94, 9.74, 10.02, 11.19]
    assert round(keep(1.5), 2) == 1.62 and round(2 - keep(1.5), 2) == .38
    assert round(float(machine(F('1.5'), F('1.62'))[1]), 2) == 6.55
    a, b = slopes(1.5, 1.62)
    assert (round(a, 2), round(b, 2), round(a / b, 2), round(12 / 13, 2)) == (9.11, 14.06, .65, .92)
    # the other place with 10 and 7: wheels 5 and 2, so y^3 - 5y + 2 = 0 = (y - 2)(y^2 + 2y - 1)
    y = 2 ** .5 - 1
    p, q = machine(2 / y, y)
    assert isclose(p, 10) and isclose(q, 7) and (round(2 / y, 2), round(y, 2)) == (4.83, .41)
    assert all(y ** 3 - 2 * y + 5 > 0 for y in (k / 100 for k in range(1000)))
    # sugar
    assert CUBES[:4] == [1, 8, 27, 64] and LAYERS == [7, 19, 37, 61] and [6 * n * n for n in (1, 2, 3)] == [6, 24, 54]
    assert 3 * 9 == 27 and 27 + 9 + 1 == 37 and 3 * 27 == 3 * 27 and 101 ** 3 - 100 ** 3 == 30301
    # the plate
    assert PARTS == [1, 3, 5, 7] and sum(PARTS) == 16 and [1 * 2, 3 * 2, 5 * 2, 7 * 2] == [2, 6, 10, 14]
    # puzzles
    assert isclose(-.3 * 2 - .6 * 1, -1.2) and isclose(-.4 * 3, -1.2)
    assert 2 * -3 * F(1, 2) * F('0.04') == F('-0.12')
    assert (6 * 1 + 2 * 1, 6 * 1 + 2 * -1) == (8, 4) == (4 * 2, 4 * 1)
    assert 3 * 4 + 2 * 4 + 2 * 3 == 26 and F('2.1') * F('3.1') * F('4.1') - 24 == F('2.691')
    assert F(-7 - 3, 4) == F('-2.5')
    last = [x * x + 1 for x in (1, 2, 4)]
    assert last == [2, 5, 17] and (F(5, 2), F(17, 5)) == (F('2.5'), F('3.4'))
    assert 3 * 5 + 1 * 5 == 20 == 2 * 10
    assert isclose(hypot(4 / 9, 1 / 3), 5 / 9) and isclose(1 / (3 / 5) ** 2 / 5, 5 / 9)
    for x, t in ((.3, .2), (1.1, .4)):
        h = 1e-5

        def f(x, t):
            return cos((x - 3 * t) ** 2)
        assert isclose((f(x, t + h) - f(x, t - h)) / 2 / h, -3 * (f(x + h, t) - f(x - h, t)) / 2 / h, rel_tol=1e-6)
    assert isclose(pi * 4 / 8 * 1, pi / 2)
    print('ok')
