"""The numbers of N2 9.3: the ring where the slanted board x + y + z = 1 cuts the round wall x^2 + y^2 = 1."""
from fractions import Fraction as F
from math import cos, isclose, pi, sin, sqrt


def height(x, y):
    return 1 - x - y


WALK = [(1, 0), (0, 1), (-1, 0), (F(-3, 5), F(-4, 5)), (0, -1), (F(3, 5), F(4, 5))]
TOP = -1 / sqrt(2)


def highest(wall, board):
    """The greatest z with x^2 + y^2 = wall and x + y + z = board."""
    return board + sqrt(2 * wall)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def along(x, y):
    """A direction along the ring: square to (2x, 2y, 0) and to (1, 1, 1)."""
    return -y, x, y - x


if __name__ == '__main__':
    assert [height(*q) for q in WALK] == [0, 0, 2, F(12, 5), 2, F(-2, 5)]
    for x, y in [*WALK, (TOP, TOP)]:
        assert isclose(x * x + y * y, 1) and dot(along(x, y), (2 * x, 2 * y, 0)) == 0 and dot(along(x, y), (1, 1, 1)) == 0
    assert along(-1, 0) == (0, -1, 1)  # from the west place a step to the south leads up
    # (0, 0, 1) = number (2x, 2y, 0) + 1 (1, 1, 1)
    for x in (TOP, -TOP):
        number = -1 / (2 * x)
        mixed = [number * a + b for a, b in zip((2 * x, 2 * x, 0), (1, 1, 1), strict=True)]
        assert all(isclose(a, b, abs_tol=1e-12) for a, b in zip(mixed, (0, 0, 1), strict=True))
    assert round(height(TOP, TOP), 3) == 2.414 and round(height(-TOP, -TOP), 3) == -.414 and round(-TOP, 3) == .707
    values = [height(cos(k * pi / 1800), sin(k * pi / 1800)) for k in range(3600)]
    assert isclose(max(values), 1 + sqrt(2)) and isclose(min(values), 1 - sqrt(2))
    # the prices
    assert isclose(highest(1, 1), 1 + sqrt(2))
    assert round(highest(1.01, 1) - highest(1, 1), 4) == .0071 and isclose(highest(1, 1.01) - highest(1, 1), .01)
    assert round(-1 / (2 * TOP) * .01, 4) == .0071
    # the question: the greatest x with x^2 + y^2 + z^2 = 1 and y + z = 1
    values = [(1 - y * y - (1 - y) ** 2, y) for y in (F(k, 100) for k in range(101))]
    assert max(values) == (F(1, 2), F(1, 2))
    print('ok')
